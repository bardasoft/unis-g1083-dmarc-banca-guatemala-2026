# Interpretación de políticas DMARC en los bancos nacionales de Guatemala

Comparación de dos métodos con datos públicos de diciembre de 2026.

- **Universidad del Istmo (UNIS)**
- **Maestría en Ciberseguridad**
- **Seminario de Investigación 1 (G1083)**
- **Prueba final de la Unidad 4**
- **Fecha de entrega del manuscrito** — 14 de diciembre de 2026
- **Corte de observación** — 4 de diciembre de 2026, hora de Guatemala

## Descargas

- [Descargar el trabajo final actualizado (PDF)](trabajo-final/Trabajo-final-G1083-DMARC.pdf?raw=true)
- [Descargar el plan de investigación actualizado (PDF)](plan-de-investigacion/Plan-de-investigacion-G1083-DMARC.pdf?raw=true)

## Cómo citar en APA 7

El autor del trabajo final y del repositorio es **Carlos Humberto Bardales Castañeda**.

### Trabajo final

Bardales Castañeda, C. H. (2026a). *Interpretación de políticas DMARC en los bancos nacionales de Guatemala: Comparación de dos métodos con datos públicos de diciembre de 2026* [Trabajo final de curso, Universidad del Istmo]. GitHub. <https://github.com/bardasoft/unis-g1083-dmarc-banca-guatemala-2026/blob/main/trabajo-final/Trabajo-final-G1083-DMARC.pdf>

**Cita en el texto** (Bardales Castañeda, 2026a)

### Repositorio de datos y código

Bardales Castañeda, C. H. (2026b). *unis-g1083-dmarc-banca-guatemala-2026* [Repositorio de datos y código]. GitHub. <https://github.com/bardasoft/unis-g1083-dmarc-banca-guatemala-2026>

**Cita en el texto** (Bardales Castañeda, 2026b)

Use las letras **a** y **b** cuando incluya ambas obras en la misma lista de referencias. Si incluye solo una, use **2026**. [APA Style, obras del mismo autor y año](https://apastyle.apa.org/style-grammar-guidelines/citations/basic-principles/same-year-author)

## En qué consiste el estudio

El estudio compara un validador de políticas DMARC basado en el RFC 9989 y un método que lee únicamente la etiqueta `p`. Los dos métodos procesaron las mismas entradas. Para cada dominio, sus resultados se compararon con una categoría fijada mediante revisión manual antes de ejecutar el código. La unidad de análisis fue un dominio principal por cada uno de los 15 bancos nacionales del directorio oficial. Las 30 consultas se distribuyeron entre Google Public DNS y Cloudflare.

Los 12 casos controlados son entradas sintéticas que permiten observar el efecto del modo de prueba, la posición de la etiqueta de versión y la presencia de más de un registro candidato. El alcance es la política directa en el nombre DNS consultado. [Directorio del Banco de Guatemala](https://www.banguat.gob.gt/page/bancos-nacionales) · [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html)

## Objetivos

Comparar el porcentaje de concordancia de cada método con el resultado de la revisión manual en el corte bancario. Para ello se caracterizaron los registros y los estados DNS, se fijó la categoría esperada de cada entrada, se midió la concordancia y se explicaron las discrepancias. [Plan de investigación actualizado en Markdown](plan-de-investigacion/PLAN.md)

## Resultados

| Conjunto | Entradas | Lectura de `p` | Validador basado en RFC 9989 | Desacuerdos entre métodos |
|---|---:|---:|---:|---:|
| Corte bancario | 15 | 15/15 (100,0 %) | 15/15 (100,0 %) | 0 |
| Casos controlados | 12 | 8/12 (66,7 %) | 12/12 (100,0 %) | 4 |

En el corte bancario, la revisión manual registró 12 clasificaciones de rechazo, dos de cuarentena y una sin política directa utilizable en el nombre consultado. Los cuatro desacuerdos de los casos controlados se explican por el modo de prueba, la presencia de dos candidatos o la posición de la etiqueta `v`. [Resultados por entrada](resultados/decisiones.csv) · [Concordancia por conjunto](resultados/concordancia.csv)

## Contenido del repositorio

| Carpeta | Contenido |
|---|---|
| [`resultados/`](resultados/) | Evidencia normalizada del corte, casos controlados, resultado de la revisión manual y resultados en CSV. |
| [`metodologia/`](metodologia/) | Procedimiento de recolección y clasificación, fuentes y script de reproducción. |
| [`plan-de-investigacion/`](plan-de-investigacion/) | Planteamiento, pregunta, objetivos, variables y diseño del trabajo. |
| [`trabajo-final/`](trabajo-final/) | Trabajo final actualizado en PDF. |

## Reproducción de los resultados

Con Git y Python 3.10 o posterior, ejecute desde una terminal:

```sh
git clone https://github.com/bardasoft/unis-g1083-dmarc-banca-guatemala-2026.git
cd unis-g1083-dmarc-banca-guatemala-2026
python metodologia/reproducir.py --verificar
```

Si su instalación invoca Python como `python3`, use ese comando. El script utiliza la biblioteca estándar y hace toda la comparación sin conexión. Lee la transcripción normalizada del registro de ejecución del 4 de diciembre y las entradas completas de los casos controlados. Después aplica ambos métodos, compara las salidas con el resultado de la revisión manual y coteja los dos CSV generados con los CSV publicados.

Para guardar copias de las tablas que genere en su equipo, ejecute `python metodologia/reproducir.py --verificar --salida salida`. En el [procedimiento metodológico](metodologia/README.md) se documentan las etiquetas conservadas en el corte histórico, las reglas aplicadas y cómo efectuar una consulta DNS en otra fecha.
