# Metodología

## Obtención de los datos

Se usó un dominio principal por cada banco de la lista del Banco de Guatemala del corte del 4 de diciembre de 2026. De cada vínculo institucional se obtuvo el nombre de dominio y se retiró el prefijo `www.` cuando aparecía. El nombre consultado fue `_dmarc.<dominio>` y el tipo solicitado fue TXT. [Banco de Guatemala, Bancos nacionales](https://www.banguat.gob.gt/page/bancos-nacionales)

Entre las 22:41:08 y las 22:41:09 de Guatemala (UTC−06:00) se enviaron 30 consultas DNS sobre HTTPS, una a cada resolutor por dominio. Se concatenaron los segmentos de cada TXT en su orden y se cotejaron el estado y el conjunto de registros de ambos resolutores. Las 15 comparaciones entre resolutores coincidieron en el corte. [API JSON de Google Public DNS](https://developers.google.com/speed/public-dns/docs/doh/json) · [API JSON de Cloudflare](https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/make-api-requests/dns-json/)

El [archivo histórico](../resultados/corte-dns-2026-12-04.json) se transcribió de la salida normalizada que quedó en el registro de ejecución de la medición y se cotejó con la Tabla A1. Conserva el orden y el número de los TXT, las etiquetas observadas que interesan a la comparación y los estados informados por ambos resolutores. Los campos `rua` y `ruf` se representan con indicadores de presencia. Las entradas [controladas](../resultados/casos-controlados.json) incluyen los TXT completos de la Tabla A2.

## Revisión manual y métodos

La [referencia manual](../resultados/referencia-manual.csv) contiene la categoría que el investigador asignó a cada entrada antes de ejecutar la comparación. Aplicó las reglas pertinentes del RFC 9989 sobre el registro utilizable, la política y el modo de prueba, cuando correspondía. Las categorías esperadas del banco y de los casos controlados corresponden a las tablas A1 y 4 del manuscrito. El CSV usa `R` para rechazo, `Q` para cuarentena, `N` para ninguna acción solicitada, `S` para sin política directa utilizable e `I` para indeterminado.

| Método | Regla de decisión |
|---|---|
| Lectura de `p` | Busca `none`, `quarantine` o `reject` como valor de `p` en los TXT de la respuesta. Una respuesta concluyente sin valor reconocido se clasifica como sin política directa utilizable. Valores distintos e incompatibles se clasifican como indeterminado. |
| Validador de política directa | Selecciona los TXT que empiezan con `v=DMARC1` y requiere un solo candidato. Interpreta la política y el modo de prueba `t`. Con `t=y`, `reject` pasa a cuarentena y `quarantine` a ninguna acción solicitada. `none` se conserva. |

Ambos métodos devuelven indeterminado ante un estado DNS temporal o incompatible. El validador también devuelve indeterminado si se repite una etiqueta decisiva `v`, `p`, `t`, `sp` o `np`. Si `p` falta o es inválida, o si `sp` o `np` se publican con un valor inválido, el prototipo admite la recuperación a `none` mediante un URI de reporte `mailto` válido. Las entradas del corte con una política utilizable se resuelven sin esa regla de recuperación. La etiqueta histórica `pct` se conserva como dato descriptivo. [Formato, sección 4.7](https://www.rfc-editor.org/rfc/rfc9989.html#section-4.7) · [Definición formal, sección 4.8](https://www.rfc-editor.org/rfc/rfc9989.html#section-4.8) · [Descubrimiento, sección 4.10](https://www.rfc-editor.org/rfc/rfc9989.html#section-4.10) · [Retiro de `pct`](https://www.rfc-editor.org/rfc/rfc9989.html#appendix-A.6)

En D06, uno de los tres TXT para `interbanco.com.gt` es candidato DMARC. Con `p=reject` y sin modo de prueba activo, la referencia manual y ambos métodos dieron rechazo. El dominio aportó una coincidencia a cada método entre 15 evaluaciones. En C04, `p=reject` con `t=y` dio cuarentena en la revisión manual y el validador. La lectura de `p` devolvió rechazo. El caso aportó una coincidencia al validador y cero a la lectura de `p` entre 12 evaluaciones.

## Cálculo y alcance

Para cada método se cuenta el número de salidas iguales a la categoría manual y se divide entre el total de entradas del conjunto. El resultado se multiplica por 100. El recuento de desacuerdos compara directamente la salida de ambos métodos. El script escribe un CSV de concordancia por conjunto y otro con la decisión y el motivo por entrada.

La revisión manual y el validador comparten reglas y datos de entrada. Por ello, la concordancia cuantifica la consistencia entre la lectura documental y el código en estas entradas. El alcance se limita a la política directa para el nombre exacto consultado. El descubrimiento jerárquico y la evaluación de mensajes individuales son etapas adicionales del protocolo. [Alcance del descubrimiento](https://www.rfc-editor.org/rfc/rfc9989.html#section-4.10.1)

## Consulta para una fecha posterior

Para documentar otro corte, use el dominio de la matriz, anote la fecha y coteje ambas respuestas. Por ejemplo, para `chn.com.gt` puede ejecutar `curl` en una terminal:

```sh
curl --get --data-urlencode "name=_dmarc.chn.com.gt" --data "type=TXT" "https://dns.google/resolve"
curl --get --header "Accept: application/dns-json" --data-urlencode "name=_dmarc.chn.com.gt" --data "type=TXT" "https://cloudflare-dns.com/dns-query"
```

Las respuestas DNS pueden cambiar con el tiempo. Para repetir las cifras del 4 de diciembre use las entradas históricas siguiendo las [instrucciones de reproducción](../README.md#reproducción-de-los-resultados).
