# Plan de investigación

**Interpretación de políticas DMARC en los bancos nacionales de Guatemala**

Comparación de dos métodos con datos públicos de diciembre de 2026

Universidad del Istmo (UNIS) · Maestría en Ciberseguridad · Seminario de Investigación 1 (G1083) · Unidad 4

**Fecha de entrega** — 14 de diciembre de 2026

**Corte del estudio** — 4 de diciembre de 2026

El diseño metodológico de la Unidad 3 sirvió de antecedente. Este plan documenta el diseño aplicado en la Unidad 4, con un solo corte y una comparación entre dos métodos de interpretación de la política DMARC.

## 1. Planteamiento y justificación

DMARC permite a los titulares de dominios publicar en el DNS el tratamiento que solicitan para los mensajes que fallan la validación. Para interpretar la política directa se debe considerar si existe un registro utilizable y si está activo el modo de prueba. Una lectura centrada en la etiqueta `p` puede asignar una categoría distinta cuando esas condiciones afectan la decisión. Documentar la regla aplicada permite revisar el diagnóstico de una política de correo bancario y repetir la comparación con las mismas entradas. [RFC 9989, secciones 4.5 a 4.10](https://www.rfc-editor.org/rfc/rfc9989.html#section-4.5)

Entre los antecedentes, Hureau et al. (2024) documentaron dificultades de interpretación de registros y diferencias en herramientas. Länge et al. (2026) desarrollaron una matriz de configuración para evaluar políticas DMARC. El estudio delimita una comparación local entre la lectura de `p` y un validador que aplica las reglas pertinentes del RFC 9989, con los mismos datos de la banca nacional guatemalteca. [Hureau et al. (2024)](https://korlabs.io/documents/2/pam2024-spoofed-emails.pdf) · [Länge et al. (2026)](https://madweb.work/papers/2026/madweb26-paper31.pdf)

## 2. Pregunta de investigación

¿Qué porcentaje de concordancia con el resultado de la revisión manual obtiene cada método al interpretar los registros DMARC públicos de los dominios principales de los bancos nacionales de Guatemala en el corte del 4 de diciembre de 2026?

## 3. Objetivos

**Objetivo general**

Comparar los porcentajes de concordancia que obtienen el validador basado en el RFC 9989 y la lectura limitada a la etiqueta p frente al resultado de la revisión manual de los registros DMARC públicos de los 15 dominios bancarios del corte del 4 de diciembre de 2026.

**Objetivos específicos**

1. Caracterizar los registros DMARC y los estados de respuesta del DNS público de los 15 dominios principales de los bancos nacionales de Guatemala consultados el 4 de diciembre de 2026.
2. Determinar el resultado de la revisión manual de cada dominio del corte y de cada caso controlado mediante la aplicación de las reglas pertinentes del RFC 9989.
3. Calcular el porcentaje de concordancia de cada método con el resultado de la revisión manual en los 15 dominios del corte bancario y en los 12 casos controlados.
4. Explicar las discrepancias de cada método con el resultado de la revisión manual a partir de las etiquetas del registro, la respuesta del DNS y la regla aplicable del RFC 9989.

## 4. Diseño, población y alcance

Estudio aplicado, cuantitativo, descriptivo y comparativo. El corte transversal se delimitó al 4 de diciembre de 2026. La comparación fue pareada porque los dos métodos recibieron las mismas entradas. El marco fue el directorio de bancos nacionales del Banco de Guatemala. Se incluyó un dominio principal por cada una de las 15 entidades que figuraban en el directorio al momento del corte. [Banco de Guatemala, Bancos nacionales](https://www.banguat.gob.gt/page/bancos-nacionales)

La unidad de análisis del corte bancario fue el dominio principal. Los 12 casos controlados constituyeron un conjunto complementario de entradas sintéticas. Cubren políticas declaradas, modo de prueba, registros candidatos múltiples, versión fuera de posición, un TXT ajeno a DMARC, `pct` histórica, respuesta sin TXT y fallo temporal del resolutor. Las dos colecciones se resumen con sus respectivos denominadores.

## 5. Operacionalización de las variables

**Tabla 1**

*Variables y definiciones operacionales*

<table>
  <tr><th><p><strong>Variable</strong></p></th><th><p><strong>Medición y procedimiento</strong></p></th><th><p><strong>Escala</strong></p></th></tr>
  <tr><td><p><strong>Independiente</strong></p><p>Método de interpretación de los registros DMARC</p></td><td><p>Se registra qué método produjo cada resultado. El validador aplica por código las reglas pertinentes del RFC 9989 y la lectura limitada se basa en la etiqueta p. Ambos reciben la misma entrada.</p></td><td><p>Nominal</p></td></tr>
  <tr><td><p><strong>Dependiente</strong></p><p>Porcentaje de concordancia con el resultado de la revisión manual</p></td><td><p><strong>Medición. </strong>Para cada método, se divide el número de coincidencias exactas con el resultado manual entre el total de entradas del conjunto y se multiplica por 100. El denominador es 15 en el corte bancario y 12 en los casos controlados.</p><p><strong>Revisión manual. </strong>Antes de ejecutar los métodos, el investigador aplicó manualmente las reglas del RFC 9989 a cada entrada para determinar si había un registro utilizable e interpretar la política y el modo de prueba, cuando correspondía. En el corte bancario, se revisaron las respuestas de Google Public DNS y Cloudflare.</p><p><strong>Función de la referencia. </strong>La categoría fijada de antemano permite comprobar si el código reproduce la interpretación manual de las mismas reglas y medir la concordancia de la lectura de p. Las categorías esperadas se registraron en las Tablas A1 y 4.</p></td><td><p>De razón</p></td></tr>
  <tr><td colspan="3"><p><strong>Dominio observado D06 (Tabla A1). </strong>De los tres TXT recuperados para interbanco.com.gt, uno comenzaba con v=DMARC1. Con p=reject y el modo de prueba inactivo (t ausente), la revisión manual asignó rechazo. El validador y la lectura de p también devolvieron rechazo. Para cada método, D06 sumó una coincidencia al numerador y se contó una vez entre los 15 dominios del denominador.</p></td></tr>
  <tr><td colspan="3"><p><strong>Caso controlado C04 (Tablas 4 y A2). </strong>El registro de prueba contenía p=reject y t=y. Al aplicar la regla del modo de prueba, la revisión manual asignó cuarentena. El validador devolvió cuarentena y la lectura de p devolvió rechazo. De los 12 casos controlados, C04 aportó una coincidencia al validador y cero a la lectura de p.</p></td></tr>
</table>

Nota. RFC 9989, secciones 4.7, 4.8, 4.10 y 9 (Herr & Levine, 2026).

Las tablas 4, A1 y A2 citadas en la matriz se pueden consultar en el [trabajo final publicado](https://github.com/bardasoft/unis-g1083-dmarc-banca-guatemala-2026/blob/main/trabajo-final/Trabajo-final-G1083-DMARC.pdf). Las categorías fueron rechazo, cuarentena, ninguna acción solicitada, sin política directa utilizable e indeterminado.

## 6. Recolección y control de calidad

1. Registrar las entidades del directorio y tomar el dominio principal del vínculo institucional de cada banco, retirando el prefijo `www.` cuando aparezca.
2. Consultar el registro TXT de `_dmarc.<dominio>` en Google Public DNS y Cloudflare mediante DNS sobre HTTPS. Registrar el nombre consultado, el momento, el estado y los TXT devueltos.
3. Concatenar los segmentos de cada TXT en orden y cotejar los estados y conjuntos de registros de ambos resolutores. Distinguir NXDOMAIN, NODATA y fallo temporal. Clasificar como indeterminado un fallo temporal o una respuesta incongruente.
4. Identificar los registros candidatos, fijar el resultado de la revisión manual y documentar las decisiones junto con las entradas de prueba.

El registro de ejecución del 4 de diciembre de 2026 documentó 30 respuestas, obtenidas entre las 22:41:08 y las 22:41:09, hora de Guatemala. El repositorio conserva una transcripción normalizada con los estados de ambos resolutores y las etiquetas utilizadas en el análisis. `rua` y `ruf` se conservan como indicadores de presencia. Los casos controlados incluyen sus TXT completos. [Google Public DNS, API JSON](https://developers.google.com/speed/public-dns/docs/doh/json) · [Cloudflare, API JSON](https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/make-api-requests/dns-json/)

## 7. Procesamiento y análisis

La lectura de `p` busca valores reconocidos (`none`, `quarantine` o `reject`) en todos los TXT recuperados. Si encuentra un solo valor distinto, lo clasifica. Un conjunto de valores incompatibles da indeterminado. Ante una respuesta concluyente sin valor reconocido, devuelve sin política directa utilizable. El validador exige un único candidato cuya primera etiqueta sea `v=DMARC1`. Con `t=y`, interpreta `reject` como cuarentena y `quarantine` como ninguna acción solicitada. El valor `none` se conserva. Ambos métodos devuelven indeterminado ante una respuesta DNS temporal o incompatible. [Especificación de la política, RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html#section-4.7) · [Descubrimiento de políticas, RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html#section-4.10)

El validador devuelve indeterminado si se repite una etiqueta decisiva (`v`, `p`, `t`, `sp` o `np`). Si `p` está ausente o es inválida, o si `sp` o `np` son inválidas, devuelve `none` cuando `rua` contiene un URI de reporte `mailto` válido. En otro caso, la política directa se clasifica como no utilizable. La etiqueta histórica `pct` se conserva como dato descriptivo.

Para cada método, se dividen las coincidencias exactas con el resultado de la revisión manual entre 15 dominios o 12 casos, según el conjunto, y se multiplica por 100. Los desacuerdos se cuentan comparando entre sí las salidas de los dos métodos. Las diferencias se explican con la regla que corresponde a cada entrada. Por ejemplo, en C04 la etiqueta `t=y` reduce de rechazo a cuarentena el tratamiento solicitado. La lectura de `p` registra rechazo y el validador registra cuarentena, igual que la revisión manual.

## 8. Etapas y productos

| Etapa | Evidencia o producto |
|---|---|
| Delimitación | Lista de 15 dominios principales y pregunta de investigación. |
| Recolección y control | Estados y TXT normalizados de dos resolutores. |
| Revisión y comparación | Categorías manuales, 12 casos controlados y comparación por entrada. |
| Verificación y difusión | Archivo de concordancia, decisiones, código y documentación en el repositorio público. |

## 9. Resultados que debe reproducir la verificación

| Conjunto | Lectura de `p` | Validador RFC 9989 | Diferencias |
|---|---|---|---|
| 15 dominios del corte bancario | 15/15 (100,0 %) | 15/15 (100,0 %) | 0 |
| 12 casos controlados | 8/12 (66,7 %) | 12/12 (100,0 %) | 4 |

Con Git y Python 3.10 o posterior, ejecute estos comandos desde una terminal para verificar las cifras de concordancia.

```sh
git clone https://github.com/bardasoft/unis-g1083-dmarc-banca-guatemala-2026.git
cd unis-g1083-dmarc-banca-guatemala-2026
python metodologia/reproducir.py --verificar
```

El script trabaja sin conexión. En la carpeta `resultados` lee `corte-dns-2026-12-04.json`, `casos-controlados.json` y `referencia-manual.csv`. La opción `--verificar` coteja `concordancia.csv` y `decisiones.csv` con los CSV publicados. Para guardar copias de los CSV calculados, añada `--salida salida` al último comando. [Repositorio público del estudio](https://github.com/bardasoft/unis-g1083-dmarc-banca-guatemala-2026)

## 10. Alcance, limitaciones y disponibilidad

Las decisiones se refieren a la política directa del nombre DNS consultado y al momento del corte. El descubrimiento de políticas heredadas y el tratamiento efectivo de mensajes corresponden a otras etapas del protocolo. Un solo revisor fijó las categorías esperadas y compartió con el validador la base normativa. La concordancia expresa consistencia en las entradas analizadas. Los registros DNS pueden variar en otro corte.

Los archivos publicados proceden del DNS público o de los casos sintéticos del estudio. Las direcciones de reporte se representan con indicadores de presencia en el corte normalizado. El repositorio conserva los datos necesarios para repetir el cálculo, los resultados y el código.

## Nota técnica sobre el uso de inteligencia artificial

Utilicé OpenAI Codex como apoyo para actualizar el plan, cotejarlo con el trabajo final y documentar la reproducción. La pregunta, los objetivos y el procedimiento se cotejaron con el manuscrito. La verificación se ejecutó con una copia del repositorio público.

## Referencias

- Banco de Guatemala. (s. f.). [Bancos nacionales](https://www.banguat.gob.gt/page/bancos-nacionales). Directorio consultado el 4 de diciembre de 2026.
- Cloudflare. (s. f.). [Using JSON with DNS over HTTPS](https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/make-api-requests/dns-json/).
- Google. (s. f.). [JSON API for DNS over HTTPS](https://developers.google.com/speed/public-dns/docs/doh/json).
- Herr, T., & Levine, J. (Eds.). (2026). [Domain-Based Message Authentication, Reporting, and Conformance (DMARC), RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html). IETF.
- Hureau, O., Bayer, J., Duda, A., & Korczyński, M. (2024). [Spoofed Emails: An Analysis of the Issues Hindering a Larger Deployment of DMARC](https://korlabs.io/documents/2/pam2024-spoofed-emails.pdf). Passive and Active Measurement.
- Länge, T., Ballreich, F. L., Hennig, A., Mayer, P., & Volkamer, M. (2026). [From Matrix to Metrics: Introducing and Applying a Configuration Matrix to Evaluate DMARC Policies](https://madweb.work/papers/2026/madweb26-paper31.pdf). MADWeb.
