---
name: gian-screen-audit
description: "Auditoría en vivo de una app completa con Playwright: inventario de pantallas, auditoría por módulo o flujo con capturas que el propio modelo analiza (reglas R1–R15, densidad y jerarquía D1–D7, acabado visual V1–V5, estados, consistencia, consola, accesibilidad básica) y re-auditoría de lo aprobado. Entrega un reporte que otro modelo puede implementar. No edita código."
license: Apache-2.0
metadata:
  author: gian
  version: "2.1.0"
  when-to-use: "Auditar o revisar pantallas en el navegador; 'audita la UI', 'audita toda la app', 'revisa con playwright', 'qué se ve mal', 'espacio desperdiciado', 'demasiados clics', 'demasiados pasos', 're-audita', 'critica el diseño', 'se ve genérico', 'qué sobra en esta pantalla'. No sirve para revisar diffs (gian-code-review), ni para implementar, ni para auditar pantallas solo desde el código (gian-how-i-code 30)."
---

# gian-screen-audit

El código puede estar bien y la pantalla no servir. Esta skill abre la app real, la recorre como quien la opera y reporta lo que estorba. No edita código de la app.

El flujo completo es de cuatro manos: un modelo audita → el usuario marca un veredicto por hallazgo → otro modelo implementa → esta skill re-audita. Quien implementa nunca declara cerrado su propio cambio.

## Modos

| Modo | Qué hace | Lee |
|---|---|---|
| `inventario` | Lista las pantallas por rol. No audita. | `references/report-format.md`, `prompts.md` |
| `auditar` | Audita un módulo, un flujo o pantallas nombradas. | `rules.md`, `coverage.md`, `checks.md`, `severity.md`, `report-format.md`, `prompts.md`; `flows.md` si es un flujo |
| `re-auditar` | Comprueba los hallazgos aprobados de un reporte anterior. | `report-format.md`, `prompts.md` y el reporte |

Sin modo y sin `inventory.md` previo, empieza por `inventario`. Con inventario y sin modo, `auditar` el siguiente módulo pendiente.

## Entradas

Pídelas una sola vez, juntas, si faltan. No las adivines.

- **Roles.** URL base de cada rol (con puerto) y cómo entrar: sesión ya abierta, o credenciales que el usuario da en el momento. No se buscan en `.env`, seeders ni archivos del proyecto. No se escriben en el reporte.
- **Viewports.** 1440 siempre. Otros solo si el usuario o el archivo de instrucciones del proyecto los declara, y solo en los módulos indicados. Cada viewport declarado lleva captura, pasada de `checks.md` y sus candidatos. Una pantalla capturada y sin medir a un ancho se lista en `Incompletas` como `<pantalla> @<ancho>`.
- **Sistema de diseño y manifiesto** (`package.json`, `composer.json` o equivalente), para saber qué componentes y librerías ya existen, y el tema o los tokens (colores, radios), que V2 necesita.
- **Prohibiciones del proyecto**, si su archivo de instrucciones las trae.
- **Escrituras declaradas**, solo para flujos (ver Seguridad).

## Carpeta de salida

Todo va a `.audits/<AAAA-MM-DD>/` en la raíz del repo auditado. Es la única ruta de salida.

- Reportes en la carpeta, capturas en `shots/<módulo>/`, scripts propios en `scripts/`, temporales en `tmp/` dentro de ella.
- No crees otras carpetas (`playwright/`, `screenshots/`, `audit-screenshots/`) ni dejes archivos en la raíz del repo.
- En cada captura que se archiva pasa la ruta completa. No confíes en la ruta por defecto de la herramienta. La captura inline del paso 3 solo sirve para mirar y no reemplaza la archivada; si la herramienta la guarda en disco, se mueve a `tmp/`.
- Si `.audits/` no está en `.gitignore`, agrégala. Es el único archivo del repo que se toca.
- Si ya existe una carpeta de otra fecha con inventario sin terminar, continúa en esa. No abras otra.
- Al cerrar cada corrida revisa `git status`. Mueve a `.audits/` cualquier archivo tuyo que haya quedado fuera, o repórtalo.

## Seguridad

- Permitido: navegar, escribir en campos, abrir menús y modales, filtrar, ordenar, y simular respuestas con interceptación de red (500, lista vacía, respuesta lenta, 403). Escribir en un campo que valida contra el servidor es lectura. Simular una respuesta por interceptación no altera datos del servidor: nunca cuenta como escritura.
- Prohibido: enviar un formulario, confirmar una acción, borrar, desvincular, disparar mensajes, llamadas o correos.
- Un control que guarda al cambiar se devuelve a su valor original y se reporta en «Valores restaurados».
- Lo que no se pueda ver sin escribir se reporta como «no verificado». No se inventa.
- Si la app no carga, repórtalo y detente.
- Ningún snapshot ni resultado guardado lleva el valor de un campo de contraseña. Antes de guardar, quita ese valor, lo hayas escrito tú o venga precargado, esté oculto o visible.
- **Única excepción, escritura declarada.** Si un flujo exige escribir para avanzar (subir un archivo, crear un borrador), se hace solo cuando el usuario declaró qué escritura, con qué dato de prueba y dónde detenerse. Nunca se da el paso que confirma. El reporte lista lo que quedó creado.

## `inventario`

1. Entra con cada rol declarado.
2. Recorre la navegación y los links de primer nivel de cada pantalla: listado, detalle, crear, editar, modales con formulario. Una captura por pantalla.
3. Cruza lo recorrido con el archivo de rutas del proyecto (router del frontend o rutas web del backend). Solo rutas que pintan una página; un endpoint que devuelve datos no es pantalla. Las que no se alcanzan desde la navegación se abren con un ID real tomado de un listado y van a «Sin enlace».
4. Por pantalla anota cada acción con efecto como `verbo + objeto` (enviar mensaje, exportar listado, eliminar usuario).
5. Agrupa en módulos y marca los flujos de varios pasos.
6. Escribe `inventory.md` y propón el orden de módulos.
7. Entrega el siguiente prompt (`references/prompts.md`, «auditar») y detente.

## `auditar`

Un módulo o un flujo por corrida. Un solo navegador: ningún subagente navega.

1. Lee `inventory.md` y toma el módulo nombrado o el siguiente pendiente.
2. **Quién y para qué.** Una frase por pantalla: quién la usa y qué viene a resolver. Si no puedes escribirla, ese es el primer hallazgo.
3. **Captura y mira.** Viewport y página completa. La captura se analiza mirándola: tú, o el subagente de visión si el host lo tiene. Sin captura abierta no hay hallazgo visual. El DOM y las mediciones solo confirman.
   - **Prueba de visión, una vez por corrida.** Abre la primera captura guardada con el lector de imágenes del host y describe tres detalles que no están en el DOM: color y posición del botón principal, la zona vacía más grande, y si algún elemento se ve desalineado o pegado, cuál; si no hay, dilo. Los tres detalles van en la línea `Visión` del reporte, salvo con subagente de visión. Si la respuesta sale genérica o el lector no abre la imagen, toma la captura inline (la herramienta de captura sin ruta de archivo) para la pasada visual. Si tampoco así ves la imagen, todo hallazgo visual va a «No verificado» y el reporte lo dice arriba.
   - Analiza la captura de viewport y la de elemento (modal, tabla, tarjeta). La página completa solo sirve para el scroll y el espacio vacío global: una imagen alta se reduce antes de llegar al modelo y no sirve para juzgar paddings, contraste ni texto chico.
   - **Pasada visual antes de medir.** Si la herramienta devuelve el snapshot al navegar, no lo uses para la pasada: las seis líneas salen solo de la imagen. En este orden, una observación por punto o «nada»:
     1. Dónde cae el ojo primero y si eso es la acción principal.
     2. La zona vacía más grande.
     3. Bordes y alineación entre bloques y entre zonas espejo.
     4. Texto cortado, encimado o pegado.
     5. Contraste del texto secundario.
     6. Qué sobra o promete otra cosa: texto, adorno o bloque que no le sirve a quien usa la pantalla; icono o texto que no corresponde a lo que hace.

     Las seis líneas de cada pantalla se escriben en `tmp/<módulo>-visual.md` antes de usar el snapshot o correr `checks.md`. Cada observación termina en una regla (R, D, V, E, C, A), en «Decisiones de diseño» o descartada con el motivo. Las seis líneas son obligatorias por pantalla, las escriba quien las escriba. Una pantalla sin sus seis líneas en `tmp/<módulo>-visual.md` no está auditada.
   - **Subagente de visión.** Si el host tiene subagentes con visión, la pasada visual de cada pantalla la hace un subagente: uno por pantalla, no por captura. Recibe la ruta de la captura de viewport y de las de elemento de esa pantalla, no la imagen pegada, y la frase de «quién y para qué»; las abre con su lector de imágenes; no recibe DOM, código ni mediciones. Hace la prueba de visión con la primera imagen y devuelve sus tres detalles y las seis líneas; se guardan en `tmp/<módulo>-visual.md`, una sección por pantalla. Si contesta que no ve la imagen, se le reenvía una vez con la ruta absoluta. Si vuelve a fallar, o el host no tiene subagentes, la pasada de esa pantalla la haces tú antes de usar el snapshot. Tu prueba de visión, una vez por corrida, se mantiene: las capturas de estados (inválido, vacío, error, menú abierto) y toda comparación entre pantallas las miras tú. La línea `Visión` del reporte dice `subagente` y lleva los tres detalles del subagente de la primera pantalla; los tuyos van al inicio de `tmp/<módulo>-visual.md`.
4. **Interactúa** y captura cada estado: tab por los controles, valor válido e inválido en cada campo con validación, cada menú y modal, hover en acciones con tooltip.
5. **Provoca estados** por interceptación: vacío, cargando, error del servidor, sin permisos, texto largo, muchas filas.
6. **Lee consola y red.**
7. **Mide** con `references/checks.md` lo que la captura mostró. Cada candidato que pasa su umbral se anota en `tmp/<módulo>-candidatos.md` con su destino: el ID del hallazgo, o descartado con lo que se vio en la captura. Ninguno queda sin destino. La medición confirma lo que viste; no lo descarta cuando el script no mide esa zona.
8. **Coherencia de acciones.** Cada botón o link lleva a lo que nombra, con el filtro aplicado y visible y la misma cantidad que anunciaba.
9. **Aplica** `references/rules.md` y `references/coverage.md`. Si es un flujo, llena primero la tabla de `references/flows.md`.
10. **Ubica la causa.** Lee el código lo justo para nombrar el componente de origen. Una causa es un hallazgo: si ya existe en otro módulo, agrega la pantalla a su lista.
11. **Cobertura.** Por pantalla marca `sí`, `parcial` o `no` en: pasada visual, interacción, estados, consola y red, medición, candidatos resueltos. `Visual` es `sí` solo si la pantalla tiene su sección con las seis líneas en `tmp/<módulo>-visual.md`. `Candidatos` es `sí` solo si tiene su sección en `tmp/<módulo>-candidatos.md`. Antes de llenar la tabla abre los dos archivos y cuenta las secciones. Cada módulo escribe sus dos archivos, aunque sus hallazgos ya existan en otro módulo. Una pantalla con la pasada visual o la medición en `no` se lista en la línea `Incompletas` del encabezado de `<módulo>.md` y no pasa a `auditada` en `inventory.md`.
12. Escribe `<módulo>.md` y actualiza `inventory.md` e `index.md` según `references/report-format.md`.
13. Entrega el siguiente prompt («implementar» y «re-auditar») y la ruta del reporte, el conteo por severidad y lo no verificado.

## `re-auditar`

1. Lee el reporte. Toma solo los hallazgos con veredicto `aprobar` o `ajustar`; en `ajustar` manda la nota del usuario. Toma también las decisiones de diseño con elección A o B y comprueba que la pantalla coincide con la opción elegida.
2. Por hallazgo: misma URL, rol, viewport y estado. Captura nueva con sufijo `-after`, abierta junto a la anterior.
3. Marca `cerrado`, `parcial` o `abierto` contra su criterio de aceptación; en una decisión de diseño, contra el texto de la opción elegida.
4. Revisa cada pantalla de la lista del hallazgo, no solo la primera.
5. Anota regresiones: algo que estaba bien en la captura anterior y ya no. Un texto, etiqueta o contenedor nuevo que el hallazgo no pedía también es regresión (R6). Si el arreglo solo «explica» la pantalla con copy, marca `parcial` y propone otra salida o descartar el hallazgo.
6. Escribe `reaudit.md`. Si quedan abiertos o parciales, entrega otra vez el prompt «implementar» limitado a esos IDs.

## Reglas

Detalle, criterio y ejemplos en `references/rules.md`.

| ID | Regla |
|---|---|
| R1 | Menú con 3 opciones o menos |
| R2 | Modal que debería ser un bloque fijo |
| R3 | Dato repetido, también dentro de un mismo campo |
| R4 | Contenedor angosto o acciones de página desalineadas |
| R5 | Tarjeta para poco contenido |
| R6 | Texto de ayuda que no agrega nada |
| R7 | Campos que se pueden unir |
| R8 | Clics o pasos de más |
| R9 | Dato interno expuesto |
| R10 | Campo verificado contra el servidor, incompleto |
| R11 | Anatomía del control |
| R12 | Control hecho a mano que una librería resuelve |
| R13 | Misma tarea, interfaces distintas |
| R14 | Confirmación a ciegas |
| R15 | Un paso contradice a otro |

Densidad y jerarquía (`references/rules.md`, familia D):

| ID | Regla |
|---|---|
| D1 | Tarjeta o panel con una franja vacía de más del 40% de su alto |
| D2 | Control ligado a otro en una fila aparte |
| D3 | Aviso de una línea más alto que su contenido |
| D4 | KPIs fuera del orden de prioridad |
| D5 | Tabla que debería ser lista o cifras en línea |
| D6 | Columna mucho más ancha que su contenido |
| D7 | Espacio libre que podría mostrar un dato existente |

Acabado visual (`references/rules.md`, familia V):

| ID | Regla |
|---|---|
| V1 | Alineación rota |
| V2 | Fuera del sistema declarado |
| V3 | Patrón que promete otra cosa |
| V4 | Elemento que no le sirve a quien usa la pantalla |
| V5 | Texto cortado en reposo |

La paleta no es hallazgo salvo que falle el contraste WCAG, que dos series no se distingan o que contradiga el tema declarado (V2). Un cambio de dirección visual va a «Decisiones de diseño».

Cobertura aparte (`references/coverage.md`): E estados, C consistencia, A accesibilidad básica, Bug consola y red.

## Límites

- No propongas código. La propuesta dice qué cambia en la pantalla y cómo se comprueba.
- El copy solo se propone; no se da por aprobado.
- No propongas copy que explique el layout, como una etiqueta sobre tarjetas o un aviso del tipo «estos totales son globales». Si solo se arregla así, no es hallazgo. Ejemplo: KPIs globales sobre una tabla filtrada son normales mientras la tabla muestre su propio conteo.
- No instales librerías. R12 recomienda; el usuario decide.
- Un hallazgo sin captura, sin criterio de aceptación o sin severidad no entra al reporte. Una propuesta de dirección visual no es hallazgo: va a «Decisiones de diseño» con dos opciones.
