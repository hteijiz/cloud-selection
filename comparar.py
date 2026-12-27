"""Comparación nominal de escenarios cloud. Python 3.10+, biblioteca estándar."""
import argparse
import csv
from decimal import Decimal as D, InvalidOperation
from pathlib import Path

CAMPOS = ("opcion periodo meses exitos estado transicion salida computo datos "
          "red_fija gb tarifa_gb observabilidad continuidad soporte otros "
          "horas tarifa_hora").split()
ESTADOS = {"cumple": 0, "pendiente": 1, "incumple": 2}


def numero(valor):
    try:
        n = D(valor)
    except (InvalidOperation, TypeError, ValueError) as error:
        raise ValueError(f"Número inválido: {valor!r}") from error
    if not n.is_finite() or n < 0:
        raise ValueError("Solo se admiten números finitos no negativos")
    return n


def leer(archivo):
    opciones = {}
    calendario = {}
    lector = csv.DictReader(archivo)
    if lector.fieldnames != CAMPOS:
        raise ValueError("Se esperaba la cabecera de ejemplo.csv en el mismo orden")
    for i, fila in enumerate(lector, 2):
        if None in fila or any(not v or not v.strip() for v in fila.values()):
            raise ValueError(f"Fila {i}: faltan o sobran datos")
        r = {k: v.strip() if k in ("opcion", "periodo", "estado") else numero(v)
             for k, v in fila.items()}
        nombre, periodo = r["opcion"], r["periodo"]
        if r["estado"] not in ESTADOS:
            raise ValueError(f"Fila {i}: estado desconocido")
        if any(r[k] <= 0 or r[k] % 1 for k in ("meses", "exitos")):
            raise ValueError("Meses y éxitos deben ser enteros positivos")
        if calendario.setdefault(periodo, r["meses"]) != r["meses"]:
            raise ValueError("Duración del período inconsistente")
        grupo = opciones.setdefault(nombre, {})
        if periodo in grupo:
            raise ValueError("Opción y período duplicados")
        grupo[periodo] = r
    if not opciones:
        raise ValueError("No hay opciones")
    for nombre, grupo in opciones.items():
        if grupo.keys() != calendario.keys():
            raise ValueError(f"{nombre}: faltan períodos")
        if len({(r["transicion"], r["salida"]) for r in grupo.values()}) != 1:
            raise ValueError(f"{nombre}: los costos únicos deben repetirse iguales")
    return opciones


def calcular(grupo, factor_red=D(1), factor_horas=D(1)):
    primero = next(iter(grupo.values()))
    unico = primero["transicion"] + primero["salida"]
    plataforma = red = trabajo = exitos = D(0)
    for r in grupo.values():
        m = r["meses"]
        plataforma += m * sum(r[k] for k in ("computo", "datos", "red_fija",
                                            "observabilidad", "continuidad", "soporte", "otros"))
        red += m * r["gb"] * r["tarifa_gb"] * factor_red
        trabajo += m * r["horas"] * r["tarifa_hora"] * factor_horas
        exitos += m * r["exitos"]
    estado = max((r["estado"] for r in grupo.values()), key=ESTADOS.get)
    total = unico + plataforma + red + trabajo
    return dict(estado=estado, unico=unico, plataforma=plataforma, transferencia=red,
                trabajo=trabajo, tco=total, por_mil=total*1000/exitos, exitos=exitos)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv", nargs="?", type=Path, default=Path(__file__).with_name("ejemplo.csv"))
    p.add_argument("--red", default="1", help="multiplicador de GB facturables")
    p.add_argument("--horas", default="1", help="multiplicador de horas operativas")
    args = p.parse_args()
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as f:
            datos = leer(f)
        resultados = {n: calcular(g, numero(args.red), numero(args.horas))
                      for n, g in datos.items()}
    except (OSError, ValueError, InvalidOperation) as error:
        p.error(str(error))
    for nombre, r in resultados.items():
        print(nombre, r["estado"], "|", " | ".join(
            f"{k}={r[k]:.4f}" if k == "por_mil" else f"{k}={r[k]:.2f}"
            for k in ("unico", "plataforma", "transferencia", "trabajo", "tco", "por_mil")))
    aptas = {n: r for n, r in resultados.items() if r["estado"] == "cumple"}
    if len(aptas) < 2:
        print("Menos de dos opciones acreditadas. No hay comparación elegible.")
    elif len({r["exitos"] for r in aptas.values()}) > 1:
        print("Volúmenes diferentes. Revisá el servicio entregado antes de comparar.")
    else:
        minimo = min(r["tco"] for r in aptas.values())
        print("Menor TCO elegible:", ", ".join(n for n, r in aptas.items() if r["tco"] == minimo))
        for n, r in aptas.items():
            print(f"{n}: diferencia sobre el mínimo {r['tco']-minimo:.2f}")


if __name__ == "__main__":
    main()
