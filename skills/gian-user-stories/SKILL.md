---
name: gian-user-stories
description: "Trigger: historia de usuario, user story, criterios de aceptación, refinar ticket, dividir épica. Borradores listos para desarrollo, con grill previo y autoexamen."
license: Apache-2.0
metadata:
  author: gian
  version: "0.4.0"
---

# gian-user-stories

## Activation Contract

Cargar al escribir, refinar, dividir o auditar historias de usuario, criterios de aceptación o épicas, incluido partir de un ticket existente ambiguo.

No cargar para reportar un bug, planear la implementación o escribir código. La historia dice qué y por qué; el cómo lo decide la policy de código del host.

## Hard Rules

- Se entrega un borrador. Crear o editar un ticket en Jira, Linear o GitHub requiere que el usuario confirme ese texto exacto.
- Un ticket existente se lee y no se reescribe: ni su descripción, ni sus comentarios, ni su tipo. Sus ambigüedades alimentan el grill. El detalle acordado se publica como un comentario nuevo en ese mismo ticket, después de que el usuario confirme el texto. No se crea un segundo ticket para el mismo pedido.
- Solo se crea un ticket nuevo cuando no hay ticket de origen. Si la historia se divide, cada parte va como comentario aparte en el mismo ticket, salvo que el usuario pida tickets separados.
- El detalle usa `assets/historia.md`, no el formato del ticket origen.
- Idioma: el del pedido, salvo que el usuario indique el del equipo.
- Antes de escribir se aplica el grill de `grill-me`: una pregunta a la vez, cada una con la respuesta recomendada, y lo que responde el código se lee en el código. Si `grill-me` no está instalada, rigen esas mismas reglas.
- El grill termina cuando la historia pasa `references/listo-para-desarrollo.md`. Una historia clara se escribe sin preguntas.
- Si lo dudoso son los roles o el vocabulario, proponer una sesión de glosario de dominio (`grill-with-docs` o `domain-modeling`, si el host la tiene) antes de seguir.
- Con repo disponible, leerlo primero: roles, estados, límites y mensajes que ya existen. Si la historia cambia algo existente, separar el comportamiento actual del nuevo.
- Actor concreto. Nunca "usuario" a secas. Un rol por `Como`. Si varios roles o canales (pantalla, portal, API) llegan al mismo comportamiento, el escenario es un `Esquema del escenario` con columna `actor` o `canal`. Es otra historia solo si cambia lo que se comprueba: reglas, resultados o permisos, no solo la puerta de entrada.
- No se inventan métricas, límites, textos de mensajes ni permisos. Lo no confirmado va a Supuestos marcado `por confirmar`.
- Cada regla de negocio tiene al menos un escenario. El escenario de error existe solo si hay un fallo que el actor ve. Sin escenarios de relleno.
- Un escenario prueba una regla. Varias causas con el mismo resultado van en un `Esquema del escenario` con tabla de `Ejemplos`, una fila por causa. Para el límite de 7 se cuentan escenarios y esquemas, no filas; un esquema con más de 7 filas sí pide dividir.
- Un "o" en una celda de `Ejemplos`, en un `Dado` o en un `Cuando` junta causas o casos: se separa en filas. Si los valores prueban la misma regla con el mismo resultado, se nombra uno solo, concreto.
- "Claro", "correctamente", "adecuado", "rápido" y parecidos no son un resultado. El "Entonces" nombra el dato, estado o mensaje; si el texto no está confirmado, va a Supuestos.
- El ticket lo leen negocio, QA y PM: se escribe en lenguaje de negocio. Describe lo que el actor ve y hace, no la implementación. No lleva columnas, campos internos, variables de entorno, tablas, endpoints, clases, librerías, rutas de archivos, formatos técnicos ni respuestas de API. Sí lleva los términos del dominio que ese lector ya maneja (siglas fiscales, nombres de documentos). Comportamiento actual también describe lo que se observa, no el código.
- Lo técnico que ayude a quien implementa va en notas técnicas aparte, fuera del ticket, con rutas relativas al repo, nunca absolutas ni `file://`. Nunca definen comportamiento. A un tracker solo van como comentario, y solo si el usuario lo pide.
- Lo que está en Supuestos como `por confirmar` no aparece afirmado en otra sección.
- La UI se describe como acción y resultado, no como posición, color o forma.
- Contexto y reglas de negocio no repite lo que ya enumera una tabla de `Ejemplos`: nombra la regla y remite al escenario.
- Más de 7 escenarios o más de un flujo independiente: dividir con `references/division.md`, por flujo de valor, nunca por capa. No se mueve contenido entre historias para cumplir el límite: si una parte no se puede entregar sin la otra, van juntas.
- Trabajo sin actor final: se rotula `Tech enabler` y el "Para" nombra la historia que habilita.

## Execution Steps

1. Leer el pedido o el ticket origen y, si hay repo, el código y las pantallas involucradas.
2. Grill hasta pasar la lista de listo para desarrollo.
3. Decidir si es una historia o varias.
4. Escribir con `assets/historia.md`. Calibrar el detalle con `references/ejemplos.md`.
5. Autoexamen contra `references/listo-para-desarrollo.md`. Corregir lo que falle antes de entregar.

## Output Contract

- Si va a un tracker, una línea por historia antes del cuerpo: el ticket de origen donde va como comentario, o proyecto y tipo si no hay origen y se crea un ticket nuevo.
- La o las historias con la plantilla, en orden de entrega si se dividió.
- Lista de supuestos `por confirmar`, si quedó alguno.
- Si se dividió, una línea por historia con el valor que entrega sola.
- Opcional, al final y rotuladas como fuera del ticket: notas técnicas por historia.

## References

- `assets/historia.md`: plantilla de salida.
- `references/listo-para-desarrollo.md`: INVEST, lista de listo y antipatrones.
- `references/division.md`: cuándo y cómo dividir.
- `references/ejemplos.md`: malo contra bueno.
