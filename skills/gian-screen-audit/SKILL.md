---
name: gian-screen-audit
description: "Auditoría en vivo de una app completa con Playwright: inventario de pantallas, auditoría por módulo o flujo con capturas que el propio modelo analiza (reglas R1–R15, estados, consistencia, consola, accesibilidad básica) y re-auditoría de lo aprobado. Entrega un reporte que otro modelo puede implementar. No edita código."
license: Apache-2.0
metadata:
  author: gian
  version: "2.0.0"
  when-to-use: "Auditar o revisar pantallas en el navegador; 'audita la UI', 'audita toda la app', 'revisa con playwright', 'qué se ve mal', 'espacio desperdiciado', 'demasiados clics', 'demasiados pasos', 're-audita'. No sirve para revisar diffs (gian-code-review), ni para implementar, ni para auditar pantallas solo desde el código (gian-how-i-code 30)."
---

# gian-screen-audit

El código puede estar bien y la pantalla no servir. Esta skill abre la app real, la recorre como quien la opera y reporta lo que estorba. No edita código de la app.

El flujo completo es de cuatro manos: un modelo audita → el usuario marca un veredicto por hallazgo → otro modelo implementa → esta skill re-audita. Quien implementa nunca declara cerrado su propio cambio.

## Modos

| Modo | Qué hace | Lee |
|---|---|---|
| `inventario` | Lista las pantallas por rol. No audita. | `references/report-format.md` |
| `auditar` | Audita un módulo, un flujo o pantallas nombradas. | `rules.md`, `coverage.md`, `checks.md`, `severity.md`, `report-format.md`; `flows.md` si es un flujo |
| `re-auditar` | Comprueba los hallazgos aprobados de un reporte anterior. | `report-format.md` y el reporte |

Sin modo y sin `inventory.md` previo, empieza por `inventario`. Con inventario y sin modo, `auditar` el siguiente módulo pendiente.

## Entradas

Pídelas una sola vez, juntas, si faltan. No las adivines.

- **Roles.** URL base de cada rol (con puerto) y cómo entrar: sesión ya abierta, o credenciales que el usuario da en el momento. No se buscan en `.env`, seeders ni archivos del proyecto. No se escriben en el reporte.
- **Viewports.** 1440 siempre. Otros solo si el usuario o el archivo de instrucciones del proyecto los declara, y solo en los módulos indicados.
- **Sistema de diseño y manifiesto** (`package.json`, `composer.json` o equivalente), para saber qué componentes y librerías ya existen.
- **Prohibiciones del proyecto**, si su archivo de instrucciones las trae.
- **Escrituras declaradas**, solo para flujos (ver Seguridad).

## Carpeta de salida

Todo va a `.audits/<AAAA-MM-DD>/` en la raíz del repo auditado. Es la única ruta de salida.

- Reportes en la carpeta, capturas en `shots/<módulo>/`, scripts propios en `scripts/`, temporales en `tmp/` dentro de ella.
- No crees otras carpetas (`playwright/`, `screenshots/`, `audit-screenshots/`) ni dejes archivos en la raíz del repo.
- En cada captura pasa la ruta completa. No confíes en la ruta por defecto de la herramienta.
- Si `.audits/` no está en `.gitignore`, agrégala. Es el único archivo del repo que se toca.
- Si ya existe una carpeta de otra fecha con inventario sin terminar, continúa en esa. No abras otra.
- Al cerrar cada corrida revisa `git status`. Mueve a `.audits/` cualquier archivo tuyo que haya quedado fuera, o repórtalo.

## Seguridad

- Permitido: navegar, escribir en campos, abrir menús y modales, filtrar, ordenar, y simular respuestas con interceptación de red (500, lista vacía, respuesta lenta, 403). Escribir en un campo que valida contra el servidor es lectura.
- Prohibido: enviar un formulario, confirmar una acción, borrar, desvincular, disparar mensajes, llamadas o correos.
- Un control que guarda al cambiar se devuelve a su valor original y se reporta en «Valores restaurados».
- Lo que no se pueda ver sin escribir se reporta como «no verificado». No se inventa.
- Si la app no carga, repórtalo y detente.
- **Única excepción, escritura declarada.** Si un flujo exige escribir para avanzar (subir un archivo, crear un borrador), se hace solo cuando el usuario declaró qué escritura, con qué dato de prueba y dónde detenerse. Nunca se da el paso que confirma. El reporte lista lo que quedó creado.

## `inventario`

1. Entra con cada rol declarado.
2. Recorre la navegación y los links de primer nivel de cada pantalla: listado, detalle, crear, editar, modales con formulario. Una captura por pantalla.
3. Por pantalla anota cada acción con efecto como `verbo + objeto` (enviar mensaje, exportar listado, eliminar usuario).
4. Agrupa en módulos y marca los flujos de varios pasos.
5. Escribe `inventory.md` y propón el orden de módulos.
6. Entrega el siguiente prompt (`references/prompts.md`, «auditar») y detente.

## `auditar`

Un módulo o un flujo por corrida. Sin subagentes: un solo navegador.

1. Lee `inventory.md` y toma el módulo nombrado o el siguiente pendiente.
2. **Quién y para qué.** Una frase por pantalla: quién la usa y qué viene a resolver. Si no puedes escribirla, ese es el primer hallazgo.
3. **Captura y mira.** Viewport y página completa. Abre la imagen y analízala tú. Sin captura abierta no hay hallazgo visual. El DOM y las mediciones solo confirman.
4. **Interactúa** y captura cada estado: tab por los controles, valor válido e inválido en cada campo con validación, cada menú y modal, hover en acciones con tooltip.
5. **Provoca estados** por interceptación: vacío, cargando, error del servidor, sin permisos, texto largo, muchas filas.
6. **Lee consola y red.**
7. **Mide** con `references/checks.md` lo que la captura mostró.
8. **Coherencia de acciones.** Cada botón o link lleva a lo que nombra, con el filtro aplicado y visible y la misma cantidad que anunciaba.
9. **Aplica** `references/rules.md` y `references/coverage.md`. Si es un flujo, llena primero la tabla de `references/flows.md`.
10. **Ubica la causa.** Lee el código lo justo para nombrar el componente de origen. Una causa es un hallazgo: si ya existe en otro módulo, agrega la pantalla a su lista.
11. Escribe `<módulo>.md` y actualiza `inventory.md` e `index.md` según `references/report-format.md`.
12. Entrega el siguiente prompt («implementar» y «re-auditar») y la ruta del reporte, el conteo por severidad y lo no verificado.

## `re-auditar`

1. Lee el reporte. Toma solo los hallazgos con veredicto `aprobar` o `ajustar`; en `ajustar` manda la nota del usuario.
2. Por hallazgo: misma URL, rol, viewport y estado. Captura nueva con sufijo `-after`, abierta junto a la anterior.
3. Marca `cerrado`, `parcial` o `abierto` contra su criterio de aceptación.
4. Revisa cada pantalla de la lista del hallazgo, no solo la primera.
5. Anota regresiones: algo que estaba bien en la captura anterior y ya no.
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

Cobertura aparte (`references/coverage.md`): E estados, C consistencia, A accesibilidad básica, Bug consola y red.

## Límites

- No propongas código. La propuesta dice qué cambia en la pantalla y cómo se comprueba.
- El copy solo se propone; no se da por aprobado.
- No instales librerías. R12 recomienda; el usuario decide.
- Un hallazgo sin captura, sin criterio de aceptación o sin severidad no entra al reporte.
