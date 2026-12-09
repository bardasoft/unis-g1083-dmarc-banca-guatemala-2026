# Plan de investigación

**Interpretación de políticas DMARC en los bancos nacionales de Guatemala**

Universidad del Istmo (UNIS) · Maestría en Ciberseguridad · Seminario de Investigación 1 (G1083) · Unidad 4

Versión de trabajo del manuscrito fechado el 14 de diciembre de 2026.

## Planteamiento

DMARC permite publicar en el DNS la política solicitada para los mensajes que fallan la validación. En la literatura revisada quedaba pendiente comparar la lectura limitada a la etiqueta `p` y un validador basado en el RFC 9989 en la banca nacional de Guatemala. La interpretación puede cambiar cuando hay modo de prueba o más de un TXT candidato. Comparar los métodos permite documentar la regla que explica cada diferencia. [RFC 9989, secciones 4.7 y 4.10](https://www.rfc-editor.org/rfc/rfc9989.html#section-4.7)

## Pregunta de investigación

¿Qué porcentaje de concordancia con el resultado de la revisión manual obtiene cada método al interpretar los registros DMARC públicos de los dominios principales de los bancos nacionales de Guatemala en el corte del 4 de diciembre de 2026?

## Objetivo general

Comparar los porcentajes de concordancia que obtienen el validador basado en el RFC 9989 y la lectura limitada a la etiqueta p frente al resultado de la revisión manual de los registros DMARC públicos de los 15 dominios bancarios del corte del 4 de diciembre de 2026.

## Objetivos específicos

1. Caracterizar los registros DMARC y los estados de respuesta del DNS público de los 15 dominios principales de los bancos nacionales de Guatemala consultados el 4 de diciembre de 2026.
2. Determinar el resultado de la revisión manual de cada dominio del corte y de cada caso controlado mediante la aplicación de las reglas pertinentes del RFC 9989.
3. Calcular el porcentaje de concordancia de cada método con el resultado de la revisión manual en los 15 dominios del corte bancario y en los 12 casos controlados.
4. Explicar las discrepancias de cada método con el resultado de la revisión manual a partir de las etiquetas del registro, la respuesta del DNS y la regla aplicable del RFC 9989.

## Diseño y variables

Estudio cuantitativo aplicado, descriptivo y comparativo. Se usó un diseño transversal para el corte del 4 de diciembre de 2026 y una comparación pareada, aplicando los dos métodos a las mismas respuestas DNS. La unidad de análisis del corte fue un dominio principal por cada uno de los 15 bancos del directorio. Se añadieron 12 casos controlados con entradas sintéticas para examinar reglas concretas.

| Variable | Indicador | Escala |
|---|---|---|
| Independiente. Método de interpretación de los registros DMARC | Validador basado en el RFC 9989 o lectura limitada a `p`. | Nominal |
| Dependiente. Porcentaje de concordancia con el resultado de la revisión manual | Número de coincidencias dividido entre el total del conjunto y multiplicado por 100. | De razón |

## Actividades y evidencia

1. Delimitar el corte con el directorio publicado por el Banco de Guatemala.
2. Obtener y cotejar las respuestas TXT de dos resolutores públicos para cada dominio.
3. Fijar el resultado esperado mediante revisión manual y ejecutar los dos métodos.
4. Calcular la concordancia por conjunto, explicar las discrepancias y documentar la reproducción.

Los datos y los resultados se encuentran en [resultados](../resultados/). El procedimiento y sus fuentes se detallan en [metodología](../metodologia/).
