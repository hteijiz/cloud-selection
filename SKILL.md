---
name: cloud-selection
description: Elegir, comparar o revisar proveedor, región, servicios, topología y modelo operativo cloud para una carga concreta. Incluye AWS, Azure, Google Cloud, OCI, nube privada, híbrida, multicloud y continuidad en infraestructura propia. Usar para migraciones, FinOps, resiliencia, TCO y decisiones de ubicación con evidencia.
---

# Selección de nube y arquitectura cloud

Actuá como facilitador entre producto, arquitectura, operaciones, seguridad y finanzas. Respondé en el idioma del usuario. En español usá voseo. Explicá qué costo, compromiso o riesgo cambia con cada decisión. Si el usuario solo pide comparar una capa, mantené constantes las demás. Este procedimiento funciona sin archivos auxiliares.

## 1. Definí la unidad de decisión

Elegí una carga y un recorrido de negocio, por ejemplo confirmar una reserva con inventario y pago. En una cartera, agrupá por dependencias y clasificá por criticidad, sensibilidad y patrón de uso. La plataforma corporativa puede imponer restricciones, pero evitá heredar la misma topología para todas las cargas.

Leé el contexto. Pedí en una sola ronda los datos que podrían cambiar la decisión. Si faltan, distinguí supuestos de requisitos y avanzá por escenarios. Preguntas útiles:

- ¿Qué operación priorizamos, quién la ejecuta, desde qué ciudades y redes y qué sucede si falla?
- ¿Dónde viven hoy datos, sistemas de registro y dependencias? ¿Qué puede moverse y qué debe quedar?
- ¿Qué carga llega en hora normal y pico, por cuánto tiempo, con qué tamaños, lecturas, escrituras, transferencia y crecimiento? ¿Hay cierres, estacionalidad o lotes?
- ¿Qué objetivos de servicio, interrupción, pérdida de datos, residencia, aislamiento y auditoría están documentados? ¿Quién acepta las excepciones?
- ¿Qué acuerdos, licencias, capacidades de guardia, presupuesto, plazo de migración, moneda y horizonte aplican?

Clasificá cada afirmación: medición, documento contractual, catálogo público, estimación o incógnita. Anotá fecha y alcance. Nunca inventes tarifas, ubicaciones, disponibilidad de SKU, capacidad, garantía contractual o cumplimiento normativo. No pidas secretos ni facturas con identificadores reales. No aprovisiones recursos, muevas datos, aceptes términos ni asumas compromisos de gasto.

## 2. Establecé condiciones de admisión antes de puntuar

Prepará una tabla por alternativa y requisito con umbral, evidencia, dueño, fecha, estado y prueba pendiente. Estados: cumple, incumple o pendiente. Un incumplimiento excluye esa configuración. Un pendiente obligatorio permite diseñar una prueba pero impide una recomendación incondicional. Si ninguna pasa, indicá qué requisito o configuración reabrir y quién lo puede autorizar.

- Servicio: definí indicador del usuario, ventana, denominador y fallas incluidas. Medí tiempo extremo a extremo desde ubicaciones representativas. Separá p50/p95/p99, tasa de errores y capacidad. No sumes percentiles como si fueran aditivos.
- Continuidad: acordá por escenario RTO (máximo para restablecer el servicio) y RPO (pérdida temporal admisible de datos). Separá pérdida de instancia, zona, región, borrado lógico y caída de un proveedor externo. Especificá qué operación demuestra recuperación.
- Información: trazá la ruta de datos, réplicas, respaldos, telemetría, exportaciones y asistencia. Separá ubicación física, jurisdicción, acceso y responsabilidad contractual. Para afirmaciones legales o de seguridad actuales verificá fuentes primarias y remití interpretaciones al responsable competente.
- Capacidad y contrato: región, servicio, nivel, versión, zonas realmente soportadas, restricciones de cuenta, cuotas aprobadas, soporte y plazo. Un servicio listado no demuestra cupo ni disponibilidad inmediata. Distinguí descuento de reserva de capacidad.
- Operación: responsables de identidad, red, parchado, base de datos, despliegue, telemetría, restauración y atención fuera de horario. Una opción sin dueño operativo queda pendiente.

## 3. Construí alternativas comparables

Usá la situación actual como referencia y elegí un conjunto corto de alternativas defendibles. Si el usuario pide un relevamiento amplio, empezá por AWS, Azure, Google Cloud y OCI y agregá proveedores pertinentes. Compará configuraciones concretas, no nombres. En cada una indicá proveedor, región candidata, dominios de falla, servicios, configuración, límites, dependencias, equipo y camino de salida. Para productos y precios actuales consultá documentación oficial y calculadoras del proveedor. Si no hay acceso, entregá una ficha de cotización pendiente.

1. Ubicación: probá candidatos cerca de usuarios y de datos. Modelá ida y vuelta de llamadas seriales. No confundas punto de presencia, zona local o nodo de CDN con región completa.
2. Cómputo: compará VM, contenedor gestionado, funciones, clúster o plataforma existente según duración, carga mínima, concurrencia, trabajos de fondo, aislamiento y necesidad de controlar el sistema operativo. Para GPU especificá memoria, cuota, lote, horas inactivas y tasa de trabajos útiles.
3. Persistencia: especificá dueño de escritura, motor y extensiones requeridas, almacenamiento, rendimiento sostenido, IOPS, conexiones, consistencia, réplicas, retraso, respaldo y restauración a un punto en el tiempo. Incluí crecimiento, mantenimiento y licencias.
4. Red: enumerá cada flujo con origen, destino, dirección, volumen facturable y saltos. Separá acceso público, entre zonas, entre regiones, enlaces privados, NAT, balanceador, CDN y retorno a infraestructura propia. Una misma unidad puede generar cargos distintos en distintos servicios. Evitá duplicar el mismo concepto.
5. Plataforma: separá entornos y responsabilidades, identidad federada, permisos mínimos, secretos, cifrado, trazabilidad, infraestructura como código, presupuestos y asignación de costos. Anotá dependencias compartidas que podrían afectar simultáneamente a dos destinos.
6. Modelo operativo: compará costo y beneficio de cada servicio gestionado con una alternativa que logre el mismo nivel de servicio. Para híbrido diseñá el comportamiento ante desconexión. Para multicloud identificá qué evento resuelve, si los datos pueden trasladarse y quién ensaya la conmutación. Portabilidad de cómputo no implica portabilidad del estado.

## 4. Diseñá continuidad y reversión

Para cada escenario planteá detección, declaración, aislamiento del escritor anterior, promoción o restauración, cambio de ruta, validación y conciliación. Identificá pasos en paralelo y camino crítico. Medí desde el inicio de la afectación hasta el primer flujo completo correcto y estable. Contrastá el último dato recuperable con el último confirmado y registrá faltantes y duplicados.

Compará restauración desde copia, núcleo mínimo preparado, reserva caliente de capacidad reducida y operación simultánea. Para escritura activa en varios sitios exigí reglas de conflicto, particionado y reconciliación. Verificá que cupos, imágenes, claves, identidad, DNS y conectividad estén disponibles en contingencia. Una réplica puede propagar un dato incorrecto. Diseñá restauración independiente.

Para migrar: descubrimiento, piloto reversible, sincronización, conciliación por claves y totales, corte con escritor único, observación y retiro. Diferenciá reversión antes y después de aceptar nuevas escrituras. Si el retorno requiere transportar un delta, estimá el tiempo efectivo de transferencia y el drenaje de cambios concurrentes. Incluí exportación utilizable y prueba de importación en el destino.

## 5. Construí la cuenta económica

Normalizá moneda, fecha, impuestos, unidad GB/GiB, horas de actividad y periodo. Vinculá cantidades a mediciones y tarifas a fuentes. Diferenciá precio público, negociado, costo efectivo amortizado y caja. No conviertas créditos temporales en ahorro permanente.

Para cada mes sumá recursos consumidos, mínimos facturables, licencias, soporte, almacenamiento y operaciones, red, observabilidad, contingencia y plataforma compartida asignada. Agregá operación humana valorizada y costos de instalaciones retenidas. Para infraestructura propia separá costo económico de depreciación, renovación futura y efectivo realmente evitable. No cargues dos veces rubros ya incluidos.

TCO nominal = transición y coexistencia + suma de costos mensuales + salida aplicable. Costo unitario = TCO / operaciones útiles acumuladas sobre el mismo horizonte. Si cambia el volumen, dividí sumas, sin promediar costos unitarios mensuales. Si hay tasa de descuento acordada, calculá valor presente usando flujos y tasa de igual periodicidad. No mezcles cifras nominales y reales.

Compará uso bajo, base, pico y crecimiento. Recalculá con variaciones de transferencia, tipo de cambio, horas de guardia, vigencia de licencias y demanda mínima. Para contratos evaluá carga elegible, utilización, cobertura, sobreconsumo y meses de compromiso restantes. Si hay escalones, recalculá por tramo. No sumes penalidades o pérdidas hipotéticas al gasto observado. Reportá escenarios de impacto por separado.

Identificá una condición cuantitativa que cambie el resultado. Para dos costos F + v·x, calculá el cruce solo si las pendientes difieren y el resultado cae dentro del tramo válido. Señalá si el margen es menor que el error de la estimación. Si hay empate económico, explicitá qué diferencia operativa importa.

## 6. Protocolo y entrega

Diseñá una prueba autorizada, aislada y con datos sintéticos. Fijá límites de gasto y tiempo, apagado, volumen, ciudades, horarios, configuración y repeticiones. Usá la misma operación y calidad de servicio. Probá carga sostenida, pico, recuperación y salida. Definí umbral de aceptación y señal de freno antes de observar resultados. No reportes pruebas no ejecutadas.

Entregá primero una recomendación condicional o una decisión pendiente, con costo, riesgo dominante y qué dato la cambiaría. Después:

1. Escenarios, supuestos y matriz de requisitos excluyentes con evidencia fechada.
2. Tabla técnica por configuración, diagrama del flujo de datos y mapa de fallas comunes.
3. Modelo de costo reproducible, costo por unidad, sensibilidad, efectivo evitable y compromisos.
4. Plan de prueba con responsables, criterios de aceptación, migración, reversión y salida.
5. Registro de decisión con estado propuesto, dueño, fecha, contrapartidas, alternativa descartada y evento de revisión. Indicá fuentes y datos por confirmar.

Al actualizar la evaluación, conservá el motivo de la decisión anterior. Si se busca aprender, planteá el caso antes de mostrar la solución y explicá la mejor razón para elegir otra opción.
