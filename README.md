# Cómo elegir una nube para producción

**La propuesta más barata cuesta 24.920 menos en dos años. El proveedor todavía no demostró que pueda recuperar el servicio durante el cierre de mes. ¿Firmarías?**

Soy [Hugo Teijiz](https://hugoteijiz.ar/es). Cuando evalúo una nube, empiezo por la operación que la empresa necesita sostener. En esta guía vas a comparar una carga en AWS, Azure, Google Cloud, Oracle Cloud Infrastructure (OCI) e infraestructura propia. El caso resuelto permite recalcular la decisión con tus costos.

[Skill completo](SKILL.md) · [Calculadora local](comparar.py) · [Escenarios editables](ejemplo.csv) · [Más guías](https://github.com/hteijiz)

**Alcance.** Los servicios mencionados sirven para armar una lista corta. Las alternativas A, B y C son diseños ficticios sin correspondencia con marcas. Las tarifas del ejercicio son inventadas y las pruebas de campo son propuestas. Las referencias oficiales al final permiten actualizar cada cotización.

## Elegí por dónde entrar

- **Dirección y finanzas.** Leé el caso, revisá el margen de la decisión en la sección 7 y discutí la recomendación de la sección 10.
- **Arquitectura y operación.** Dibujá un recorrido, identificá las dependencias compartidas y diseñá una prueba de recuperación antes de cotizar redundancia.
- **Con IA.** Copiá [SKILL.md](SKILL.md) en tu asistente o guardalo en la carpeta `cloud-selection` del directorio de skills de un agente compatible. El skill se puede usar por separado.
- **Con Python.** Descargá [comparar.py](comparar.py) y [ejemplo.csv](ejemplo.csv) en una carpeta. Ejecutá `python3 comparar.py` con Python 3.10 o posterior. Funciona sin cuenta cloud, sin dependencias adicionales y sin enviar datos.

> Tenemos usuarios en Buenos Aires, Montevideo y Bogotá. El ERP sigue en nuestra infraestructura y la demanda se triplica durante el cierre. Compará conservar, migrar por etapas y trasladar toda la carga. Necesito saber qué regiones y servicios evaluar, qué probar desde cada ciudad, qué costos cambian con el volumen y qué evidencia pedir antes de contratar. Marcá las incógnitas.

## 1. El caso que vamos a resolver

Una plataforma B2B recibe pedidos y entrega comprobantes y archivos adjuntos. La API pública, el registro transaccional, el ERP y el almacenamiento de archivos tienen necesidades distintas. Una pausa en los reportes puede esperar. Un pedido confirmado dos veces requiere intervención de Operaciones.

| Dato del ejercicio | Condición |
|---|---|
| Horizonte | 18 meses normales y 6 de pico en dos años |
| Operación útil | Un pedido confirmado y conciliado, contado una sola vez |
| Demanda | 1 millón de pedidos en un mes normal y 3 millones en un mes de pico |
| Transferencia facturable | 20.000 y 60.000 GB al mes respectivamente, incluidos adjuntos |
| Experiencia | p95 de confirmación ≤ 900 ms por ciudad en el ensayo de pico |
| Servicio | 99,9% de intentos válidos con respuesta de negocio correcta dentro de 2 s por mes |
| Pérdida de una zona | Restablecer el flujo completo en 30 minutos, sin perder pedidos confirmados |
| Pérdida regional | Recuperar en 4 horas con un punto de restauración de hasta 15 minutos y conciliar antes de reabrir |
| Equipo | Una guardia compartida. La restauración debe poder ejecutarla una segunda persona |
| Datos | Destinos de almacenamiento, respaldos y registros sujetos a aprobación del responsable |

Los números describen este ejercicio. El objetivo mensual y la tolerancia de desastre se evalúan por separado. Si el servicio recibe un millón de intentos válidos, el presupuesto al 99,9% es de 1.000 resultados fallidos. Un corte permitido por el plan de recuperación puede igualmente consumir todo el presupuesto. Acordá de antemano qué entra en cada indicador.

**Pregunta para dirección.** Si la recuperación regional admite perder 15 minutos de base, ¿de dónde se reconstruyen los pedidos confirmados durante esos minutos? Si la respuesta es «de ningún lado», hace falta cambiar la promesa, el diseño del registro o el objetivo de pérdida. Una copia replicada con retraso no resuelve esa contradicción.

## 2. Separá las decisiones que suelen llegar juntas

| Decisión | Evidencia para tomarla | Error habitual |
|---|---|---|
| ¿Qué mover? | Inventario de dependencias, sensibilidad y costo evitable | Trasladar todos los sistemas por igual |
| ¿Dónde? | Regiones candidatas, rutas reales, restricciones y catálogo | Elegir por proximidad geográfica |
| ¿Cómo ejecutar? | Duración, concurrencia, memoria, arranque y trabajo de guardia | Comprar un clúster para cualquier contenedor |
| ¿Dónde escribe el sistema? | Invariantes, latencia, consistencia y recuperación | Distribuir escrituras sin resolver conflictos |
| ¿Qué falla debe tolerar? | Impacto de perder instancia, zona, región o dependencia externa | Presuponer que una réplica cubre cualquier falla |
| ¿Cómo contratar? | Demanda mínima sostenida, horizonte, precio efectivo y salida | Comprometer el pico anual todo el año |

En una cartera, identificá grupos que deben moverse juntos. Si la API hace doce consultas secuenciales al ERP por pedido, migrar solo la API puede empeorar la respuesta. En cambio, un proceso de generación de reportes sobre datos exportados podría funcionar de manera independiente.

### Cuatro caminos de modernización

- **Conservar.** Medí lo que cuesta renovar, operar y recuperar la plataforma actual. Separá infraestructura ya pagada de gastos que sí desaparecerían.
- **Trasladar casi sin cambios.** Útil ante un vencimiento cercano. Incluí licencias, discos, enlaces y la continuidad de la guardia. Cambiar el alojamiento deja pendientes problemas del software.
- **Adoptar servicios gestionados.** Probá primero compatibilidad de motor, extensiones, límites, restauración y exportación. Medí qué tareas humanas se eliminan y cuáles se transforman.
- **Rediseñar un límite.** Justificá el cambio con un resultado concreto. Por ejemplo, permitir que el cliente descargue un archivo sin volver a consultar al ERP ni ocupar una instancia de la API.

## 3. AWS, Azure, Google Cloud y OCI en la misma mesa

Usá esta tabla como índice de servicios para investigar. Las filas agrupan necesidades parecidas. Cambian el contrato de ejecución, el escalado, los mínimos facturables y las garantías de cada servicio.

| Necesidad | AWS | Azure | Google Cloud | OCI |
|---|---|---|---|---|
| Máquina virtual | EC2 | Azure Virtual Machines | Compute Engine | OCI Compute |
| Contenedores con menor gestión de nodos | ECS con Fargate | Azure Container Apps | Cloud Run | Container Instances |
| Kubernetes gestionado | EKS | AKS | GKE | OKE |
| Funciones | Lambda | Azure Functions | Cloud Run functions | OCI Functions |
| PostgreSQL gestionado para investigar | RDS for PostgreSQL | Azure Database for PostgreSQL | Cloud SQL for PostgreSQL | OCI Database with PostgreSQL |
| Objetos | Amazon S3 | Blob Storage | Cloud Storage | Object Storage |
| Enlace privado dedicado para evaluar | Direct Connect | ExpressRoute | Cloud Interconnect | FastConnect |

### Cómo descartar candidatos con evidencia

**AWS.** Para una API en contenedor compararía ECS con Fargate con una alternativa en EC2. Agregaría EKS si se necesitan capacidades concretas de Kubernetes. Dibujaría la ruta de salida de cada tarea privada y cotizaría horas de gateway, datos procesados, transferencia aplicable y posibles recorridos entre zonas.

**Azure.** En una empresa que ya usa identidad y contratos de Microsoft, validaría si las condiciones comerciales se aplican a los SKU y regiones elegidos. Compararía App Service, Container Apps y AKS según la operación requerida. Confirmaría si cada recurso está fijado a una zona o tiene redundancia de zona configurada.

**Google Cloud.** Para tráfico intermitente contrastaría Cloud Run con GKE usando concurrencia real, instancias mínimas, tiempos de arranque y conexiones a la base. Si existe una plataforma analítica, mediría cuántos datos viajan para cada consulta y dónde se ejecuta el trabajo pesado.

**OCI.** Si una dependencia principal es Oracle Database, pediría validar versiones, opciones habilitadas, licenciamiento y condiciones de soporte con el contrato concreto. Compararía la ubicación de aplicación y base, los dominios de disponibilidad y los dominios de falla de la región. Un dominio de falla dentro de un dominio de disponibilidad aporta un aislamiento distinto al de otro sitio regional.

**Infraestructura propia o privada.** Incluí capacidad ociosa útil, renovación, espacio, energía, enlaces redundantes, soporte, personas, respaldos fuera del sitio y simulacros. Si una instalación debe continuar por otra carga, migrar esta aplicación puede liberar servidores sin cancelar el contrato del edificio.

### Qué pedir en una cotización comparable

Para cada alternativa guardá fecha, moneda, región, SKU, versión, sistema operativo, cantidad de réplicas, capacidad mínima, duración activa, almacenamiento, IOPS, operaciones, tráfico por ruta, retención, soporte, descuento y vigencia. Adjuntá la estimación exportada y anotá las diferencias con la factura real o el contrato.

Dos VM con la misma cantidad de vCPU pueden procesar distinto número de pedidos. Medí rendimiento sostenido, memoria, ancho de banda y límites de disco con la misma carga. Normalizá por operación útil en el mismo objetivo de servicio.

## 4. Región, red y datos para un equipo en Latinoamérica

Para el ejercicio, investigaría São Paulo, Santiago y Bogotá donde cada proveedor ofrezca la configuración requerida. Son candidatos para estudiar y no una afirmación de que las cuatro nubes tengan allí todos los servicios. También conservaría una región de referencia junto al sistema de registro actual. Verificá los catálogos por producto, la cuenta concreta y la posibilidad de ampliar cuotas.

| Desde dónde medir | Qué comparar | Para qué sirve |
|---|---|---|
| Buenos Aires, Montevideo y Bogotá | Redes de clientes, conexión, aplicación y circuito completo | Detectar una ciudad perjudicada por el promedio regional |
| API hacia ERP | Tiempo de ida y vuelta, número de llamadas y bytes | Saber cuánto cuesta separar ambos componentes |
| Aplicación hacia base | Tiempo de consulta, espera de conexión y bloqueos | Separar problemas de red de problemas de consultas |
| Origen hacia almacenamiento y CDN | Bytes al origen y al usuario, aciertos de caché y caducidad | Evitar asumir que toda descarga carga el origen |
| Primario hacia contingencia | Bytes replicados, retraso y tiempo de puesta al día | Estimar costo y pérdida posible en una caída |

**Ejemplo de latencia.** Si cada una de doce llamadas secuenciales agrega 35 ms frente al diseño actual, el camino puede sumar unos 420 ms. Una operación que tardaba 550 ms pasaría a unos 970 ms bajo ese supuesto. Es una estimación del recorrido, no una predicción del p95. Para validarla, trazá pedidos completos. Probá agrupar consultas, mover la decisión cerca del dato o quitar pasos no críticos de la respuesta inmediata.

**Ejemplo de concentración.** Tres millones de pedidos repartidos uniformemente en 30 días equivalen a 1,16 pedidos/s. Si 10% llega durante una hora de cierre, esa hora promedia 83,33 pedidos/s. El volumen mensual sirve para estimar gasto. El patrón por minuto y las ráfagas determinan si el sistema aguanta.

### Preguntas sobre residencia y operación

Ubicá por separado base, caché, objetos, réplicas, respaldos, logs, trazas, exportaciones y acceso de asistencia. Definí quién puede operar cada entorno, recuperar claves, aprobar cambios y restaurar datos. Registrá qué cubre el proveedor, qué configura tu equipo y qué se prueba. La selección de una región por sí sola no acredita obligaciones legales o contractuales. Pedí validación al responsable de cada obligación antes de mover datos.

## 5. Alta disponibilidad, recuperación y salida

| Diseño | Qué permite ensayar | Qué puede quedar pendiente |
|---|---|---|
| Copia y restauración | Reconstruir un estado anterior en infraestructura disponible | Tiempo de aprovisionamiento, restauración, reconstrucción de índices y conciliación |
| Núcleo mínimo preparado | Mantener una base o componentes esenciales listos para ampliar | Cuotas, automatización y tiempo de encendido |
| Entorno secundario reducido | Atender una fracción del tráfico y crecer tras una falla | Capacidad suficiente bajo pico y dependencias compartidas |
| Operación activa en dos destinos | Mantener servicio ante la pérdida de un destino | Escrituras simultáneas, orden, consistencia, costo de operación y retorno |

Una réplica puede propagar un borrado. Una copia puede tardar horas en restaurarse. Una plataforma distribuida puede depender del mismo sistema de identidad o del mismo ERP. Probá cada evento por separado.

### Simulacro con reloj

En un entorno aislado y autorizado, generá pedidos con identificadores conocidos. Registrá el último confirmado antes del evento, el último recuperable y la lista de diferencias. Los tiempos siguientes son un ejemplo de planificación secuencial.

| Paso | Minutos | Acumulado |
|---|---:|---:|
| Detectar y declarar la incidencia | 4 | 4 |
| Impedir que el escritor anterior siga aceptando cambios | 3 | 7 |
| Promover el destino y habilitar la aplicación | 8 | 15 |
| Cambiar rutas y validar dependencias | 5 | 20 |
| Conciliar pedidos y ejecutar una compra completa | 12 | 32 |

Para el objetivo zonal de 30 minutos, este plan falla por dos minutos. La aplicación ya respondía al minuto 20. Todavía faltaba demostrar que los pedidos estaban correctos. Identificá qué pasos pueden transcurrir en paralelo y volvé a medir el camino crítico. Evitá recortar la conciliación para mejorar el informe.

**RPO en la práctica.** Si el último estado recuperable es de las 10:04 y la caída ocurrió a las 10:12, hay una ventana de ocho minutos por investigar. Contá operaciones faltantes, repetidas y fuera de orden. El reloj solo no revela cuántos pedidos hay que reparar.

### ¿Una nube, dos regiones o dos proveedores?

Dos zonas pueden cubrir una falla local si todas las dependencias críticas también la toleran. Para una indisponibilidad regional hay que evaluar otro destino y su estado. Agregar otra nube tiene sentido cuando resuelve un riesgo identificado, una obligación o una necesidad de capacidad que una alternativa más simple no cubre.

En un esquema híbrido, especificá si la sucursal puede operar desconectada, qué queda pendiente y cómo se resuelven conflictos al volver. En multicloud, probá si la recuperación depende de una imagen, clave, identidad, DNS o licencia que quedó en el proveedor afectado. Presupuestá dos modelos de operación y el ensayo de retorno.

## 6. Construí la factura antes de discutir descuentos

| Rubro | Unidad útil | Qué suele quedar afuera |
|---|---|---|
| Cómputo | Horas por tamaño o consumo por petición | Mínimos, arranque, réplicas, trabajos nocturnos y entornos de prueba |
| Datos | Capacidad, IOPS, solicitudes y procesamiento | Crecimiento, índices, restauración, versiones, retención y exportación |
| Red | GB por ruta y horas de infraestructura | Procesamiento de NAT, saltos entre zonas, enlaces y balanceo |
| Observabilidad | Ingesta, retención y consultas | Trazas adicionales durante un incidente |
| Continuidad | Copias, réplica, destino y simulacro | Almacenamiento temporal para restaurar y capacidad de retorno |
| Operación | Horas, guardia, soporte y licencias | Parches, mantenimiento, incidentes y coordinación con terceros |
| Transición y salida | Jornadas, coexistencia, datos y contratos | Validación del destino y gastos que continúan tras migrar |

Para un archivo de 20 MB descargado una vez por un millón de pedidos, el volumen sería 20.000 GB decimales. Si una CDN responde 75% de los bytes desde caché, quedarían 5.000 GB que buscar en origen bajo ese supuesto. La entrega al cliente puede seguir facturándose. Calculá cada tramo y su tarifa. No restes los mismos bytes dos veces.

**Compromisos.** Suponé que se pagan 100 unidades de uso a 0,70 en lugar de 1 bajo demanda. Si consumís 60 y no reasignás el resto, pagás 70 frente a 60. Utilización del compromiso = 60/100. Cobertura del uso elegible = 60/60. Tener cobertura del 100% puede coexistir con una mala compra. Comprobá condiciones de flexibilidad, horizonte y capacidad por separado.

## 7. Laboratorio de 24 meses

| Configuración ficticia | Hipótesis | Evidencia supuesta en el ejercicio |
|---|---|---|
| A · Híbrida | ERP e inventario cerca del origen, API operada por el equipo, enlace dedicado | Cumple los umbrales acordados en ambos períodos |
| B · Gestionada | API y base gestionadas, integración desacoplada y menor carga operativa | Cumple, con más gasto variable de transferencia |
| C · Alternativa regional | Plataforma con menor tarifa variable y otro destino de contingencia | Falta comprobar que pueda recuperar el pico con las cuotas disponibles |

Las cifras están en una moneda común ficticia, sin impuestos ni descuento financiero. El total combina costos únicos y recurrentes. Las horas se valorizan a 40 por hora. Los tres diseños atienden 36 millones de pedidos en el horizonte.

```bash
python3 comparar.py
python3 comparar.py ejemplo.csv --red 1.10
python3 comparar.py ejemplo.csv --horas 0
```

| Costo acumulado | A | B | C |
|---|---:|---:|---:|
| Transición y salida | 8.000 | 16.000 | 20.000 |
| Plataforma y servicios sin transferencia variable | 92.400 | 77.400 | 76.800 |
| Transferencia variable | 21.600 | 50.400 | 14.400 |
| Trabajo operativo valorizado | 40.320 | 17.280 | 24.960 |
| **TCO nominal** | **162.320** | **161.080** | **136.160** |
| Costo por 1.000 pedidos | 4,5089 | 4,4744 | 3,7822 |
| Estado | Cumple | Cumple | Pendiente |

**Reconstruí la cuenta de B.** En un mes base, plataforma 3.000 + 20.000 GB × 0,07 + 16 horas × 40 = 5.040. En un pico, 3.900 + 60.000 × 0,07 + 24 × 40 = 9.060. Total = 16.000 + 18 × 5.040 + 6 × 9.060 = 161.080.

### Tres preguntas que cambian la decisión

**¿Cuánto puede crecer la transferencia antes de que gane A?** La diferencia B menos A es −30.040 + 28.800 × factor de transferencia. Se igualan alrededor de 1,0431. Con apenas 4,31% más de GB facturables que los previstos, la ventaja de B se agota si todo lo demás permanece constante. Con 10% más, A cuesta 164.480 y B 166.120. Si cambia el tramo tarifario, rehacé el cálculo.

**¿Realmente recuperamos el tiempo?** B libera 576 horas en dos años frente a A. Sin valorar horas, A cuesta 122.000 y B 143.800. El punto de equilibrio es 21.800 / 576 ≈ 37,85 por hora. Si el equipo sigue cobrando igual, el beneficio depende de qué haga con esas horas. El comando con horas cero aísla el efecto de esa partida. No representa por sí solo un flujo de caja.

**¿Cuánto vale investigar C?** Frente a B hay una diferencia de 24.920. Es el margen bruto disponible en el escenario, no un presupuesto automático para pruebas. Si obtener capacidad de contingencia agregara 1.200 mensuales, C sumaría 28.800 y terminaría en 164.960. Aun pasando la prueba, perdería su ventaja frente a B.

### Formato del CSV

Una fila por opción y tipo de mes. Mantené la cabecera del ejemplo y usá punto decimal. Cada opción debe incluir los mismos períodos, con igual cantidad de meses por período.

- `opcion`, `periodo`, `meses`, `exitos`: identificadores, repeticiones del período y operaciones útiles **por mes**.
- `estado`: cumple, pendiente o incumple. Se conserva el peor estado. Es una conclusión humana que debe tener evidencia.
- `transicion`, `salida`: importes únicos repetidos iguales en las filas de la opción. El programa los suma una sola vez.
- `computo`, `datos`, `red_fija`, `observabilidad`, `continuidad`, `soporte`, `otros`: importes mensuales ya calculados. Asigná cada cargo una sola vez.
- `gb`, `tarifa_gb`: volumen facturable mensual y tarifa efectiva por GB. Con varias rutas, calculá primero el costo de cada ruta y dividí la suma por el volumen total. Si no hay tráfico, usá cero en ambos campos.
- `horas`, `tarifa_hora`: trabajo operativo mensual y valor por hora. Evitá incluir también esas horas en soporte.

El programa usa aritmética decimal. Cambia una variable por vez o combiná los multiplicadores. No consulta catálogos ni aplica descuentos, impuestos, tipos de cambio o crecimiento automáticamente. Para costos por tramos o cambios de moneda, precalculá cada tipo de mes por separado. Los multiplicadores se aplican a todas las opciones. Para afectar una sola, editá una copia del CSV.

## 8. Prueba de campo antes de contratar

1. **Congelá el alcance.** Seleccioná una operación, la versión de la aplicación, la base de prueba y el perfil de tráfico. Definí un límite de gasto, un responsable de apagado y una regla de suspensión.
2. **Medí una referencia.** Registrá el flujo actual con la misma carga que usarás en los candidatos. Separá pedidos completos, reintentos y descargas. Anotá la distribución real por ciudad.
3. **Ejecutá un ensayo acotado.** Como punto de partida, tres corridas alternadas por configuración con 10 minutos de calentamiento, 30 minutos de carga y 10 de recuperación. Hacé otra corrida en frío. Ajustá la duración si la carga tiene ciclos más largos. Guardá el número de muestras por ciudad y la tasa ofrecida y completada.
4. **Verificá la falla dominante.** En un entorno de prueba autorizado, simulá pérdida de una dependencia, medí recuperación y validá el estado final. Para C exigí evidencia de capacidad en el destino bajo el pico previsto.
5. **Reconciliá el costo.** Compará telemetría de consumo, calculadora y cargos observados cuando estén disponibles. Revisá especialmente horas mínimas, egreso, telemetría y recursos que quedaron activos.
6. **Probá salir.** Exportá un conjunto sintético representativo, importalo en un destino alternativo y compará claves, totales, relaciones y operaciones que dependen de funciones específicas del motor.

### Hoja para registrar evidencia

| Prueba | Umbral del caso | Medición a adjuntar | Dueño |
|---|---|---|---|
| Pedido completo | p95 ≤ 900 ms por ciudad | Trazas y errores por corrida | Ingeniería |
| Pérdida zonal | ≤ 30 min y cero confirmados perdidos | Cronología y conciliación por ID | Operaciones |
| Recuperación regional | ≤ 4 h, RPO ≤ 15 min y conciliación | Estado anterior, restaurado y reconstruido | Datos |
| Cuota de contingencia | Sostener el pico acordado | Confirmación y ensayo en destino | Plataforma |
| Ubicación de datos | Todos los destinos aprobados | Mapa y condiciones revisadas | Responsable de datos |
| Costos | Explicar el desvío que podría invertir A/B | Exportación, cantidades y tarifas fechadas | Finanzas |

## 9. Migración y marcha atrás

En una migración de 10 TB decimales por un enlace de 1 Gbit/s que sostiene 60% de esa tasa, el mínimo teórico de transferencia ronda 37 horas. Si durante ese tiempo el origen sigue cambiando a 20 MB/s, de los 75 MB/s útiles quedan 55 MB/s netos para reducir el atraso. Con sincronización continua ideal, 10 millones de MB / 55 MB/s ≈ 50,5 horas. Faltan validación, reintentos y ventanas de cambio.

Antes del corte definí un escritor principal. Sincronizá, compará y acordá quién detiene el proceso si aparece una diferencia. Mientras el nuevo destino no haya aceptado escrituras, volver al origen puede ser sencillo. Después de aceptar pedidos nuevos, necesitás transportar y conciliar esos cambios antes de volver. Cambiar DNS solamente puede dejar dos historias de pedidos incompatibles.

## 10. Mi decisión para el caso

**Mantendría A durante la validación y probaría C antes de asumir un compromiso de largo plazo.** Entre las opciones acreditadas, B tiene el menor TCO previsto. Su ventaja es de apenas 1.240 en dos años y depende del valor de las horas liberadas y de una previsión de transferencia muy ajustada.

Le pediría a Operaciones una prueba de recuperación de C, a Finanzas los costos evitables de A y al equipo de producto un destino concreto para las 576 horas. Si C cumple, repetiría la cuenta con su costo completo. Si falla y el tráfico se mantiene dentro del margen previsto, elegiría B cuando la capacidad liberada tenga un uso demostrable.

**Registro de decisión reutilizable.** Guardá fecha y dueño, flujo, alternativas concretas, restricciones, evidencia, costo por unidad, propuesta, consecuencia aceptada, condición de reversión y próxima revisión. Para este caso revisaría al primer cierre mensual y al primer pico, o antes si cambia la cuota, la tarifa o el volumen previsto.

## Fuentes oficiales y herramientas de cotización

| Plataforma | Regiones y arquitectura | Estimación |
|---|---|---|
| AWS | [Servicios por región](https://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/) · [Cómputo](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-compute-service.html) · [Aislamiento](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/regions.html) · [NAT](https://docs.aws.amazon.com/us_us/vpc/latest/userguide/nat-gateway-pricing.html) | [AWS Pricing Calculator](https://calculator.aws/) |
| Microsoft Azure | [Regiones](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/azure-setup-guide/regions) · [Productos](https://azure.microsoft.com/en-us/explore/global-infrastructure/products-by-region/table) · [Zonas](https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview) · [Cómputo](https://learn.microsoft.com/es-es/azure/architecture/guide/technology-choices/compute-decision-tree) | [Azure Pricing Calculator](https://azure.microsoft.com/en-us/pricing/calculator/) |
| Google Cloud | [Ubicaciones](https://cloud.google.com/about/locations) · [Topologías](https://docs.cloud.google.com/architecture/deployment-archetypes) · [GKE y Cloud Run](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gke-and-cloud-run) | [Google Cloud Pricing Calculator](https://cloud.google.com/products/calculator) |
| Oracle Cloud | [Regiones](https://www.oracle.com/cloud/public-cloud-regions/) · [Dominios](https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm) · [Contenedores](https://docs.oracle.com/en-us/iaas/Content/container-instances/overview-of-container-instances.htm) | [OCI Cost Estimator](https://www.oracle.com/cloud/costestimator.html) |

Para profundizar, consultá [FinOps Foundation sobre costo unitario](https://www.finops.org/wg/introduction-cloud-unit-economics/), [utilización y cobertura](https://www.finops.org/assets/terminology/), [estrategias de recuperación de AWS](https://docs.aws.amazon.com/wellarchitected/2022-03-31/framework/rel_planning_for_recovery_disaster_recovery.html) y [Google Cloud Well-Architected Framework](https://docs.cloud.google.com/architecture/framework).

También podés seguir con mis guías de [selección de stack](https://github.com/hteijiz/tech-stack-selection) y [modelos de lenguaje](https://github.com/hteijiz/llm-selection), o [conversar sobre una decisión de arquitectura](https://hugoteijiz.ar/es/what-i-do).
