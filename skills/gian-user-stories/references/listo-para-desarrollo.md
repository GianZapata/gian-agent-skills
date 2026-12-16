# Listo para desarrollo

Sirve dos veces: el grill termina cuando todo pasa, y el autoexamen la recorre antes de entregar.

## Lista

- [ ] El actor es un rol concreto que existe en el sistema o en el glosario, y el `Como` nombra uno solo.
- [ ] El "Para" es un beneficio, no la misma acción reescrita.
- [ ] Cada regla de negocio tiene un escenario que la prueba.
- [ ] Cada "Entonces" se puede verificar sin interpretar: un dato, un estado, un mensaje, un cambio visible.
- [ ] Ningún número, límite, mensaje o permiso salió de la nada. Si no se confirmó, está en Supuestos con `por confirmar`.
- [ ] Fuera de alcance nombra al menos lo que alguien podría asumir que va incluido.
- [ ] Si cambia algo existente, Comportamiento actual dice qué pasa hoy.
- [ ] No hay escenarios de relleno ni secciones vacías.
- [ ] Tiene 7 escenarios o menos (cada esquema cuenta uno; un esquema con más de 7 filas no pasa) y un solo flujo independiente.
- [ ] Ningún escenario mezcla varias reglas. Varias causas con el mismo resultado están en un `Esquema del escenario`.
- [ ] Ninguna celda de `Ejemplos`, `Dado` ni `Cuando` lleva "o" entre causas, casos o actores. Buscar " o " en esas líneas.
- [ ] Contexto y reglas no repite filas de `Ejemplos`.
- [ ] El ticket está en lenguaje de negocio: ninguna columna, variable de entorno, clase, endpoint, librería, ruta de archivo, formato técnico ni respuesta de API. Lo técnico está en las notas aparte, fuera del ticket.
- [ ] Las notas técnicas aparte no llevan rutas absolutas ni enlaces `file://`; los archivos van con ruta relativa al repo.
- [ ] Nada marcado `por confirmar` en Supuestos se afirma en otra sección.

## Si se dividió

- [ ] La primera historia entrega valor de punta a punta por sí sola. Si no puede por una dependencia técnica, se dice en el valor de esa historia.
- [ ] Ninguna historia guarda o habilita algo que otra valida o completa: si no se puede entregar sola, se juntan.
- [ ] Dos historias no comparten casi los mismos escenarios cambiando solo el actor o el canal; si es así, son una con columna `actor` o `canal`.
- [ ] Cada historia lista en Dependencias todas las historias que necesita, incluidas las que su texto menciona (pantallas, acciones o flujos de otra historia).

## INVEST

| Letra | Pregunta | Si falla |
| --- | --- | --- |
| Independiente | ¿Se entrega sin esperar otra historia del mismo lote? | Reordenar o fusionar |
| Negociable | ¿Deja el cómo abierto? | Mover el cómo a las notas técnicas aparte |
| Valiosa | ¿El actor nota algo al terminar? | Rotular `Tech enabler` o fusionar |
| Estimable | ¿Quien la lea sabe qué tocar? | Grill o leer el repo |
| Pequeña | ¿Cabe en una iteración? | `division.md` |
| Testeable | ¿Cada escenario tiene resultado verificable? | Reescribir el "Entonces" |

## Antipatrones

| Antipatrón | Corrección |
| --- | --- |
| "Como usuario" | Rol concreto |
| "Rápido", "fácil", "intuitivo" | Número o pasos confirmados, o Supuesto `por confirmar` |
| "Error claro", "se guarda correctamente" | El mensaje, dato o estado concreto, o Supuesto `por confirmar` |
| Un escenario con cinco causas de rechazo | `Esquema del escenario` con una fila de `Ejemplos` por causa |
| Fila "vencido o con vigencia futura" | Una fila por causa; si son el mismo caso, un solo ejemplo concreto |
| "Como contador o administrador", o un escenario con tres actores | Un rol por `Como`; columna `actor` si el comportamiento es el mismo, otra historia si cambia |
| Historia del panel y otra del portal con los mismos escenarios | Una historia con columna `canal` |
| Mover un caso a otra historia para quedar en 7 | Contar esquemas, no filas; dividir solo por flujo de valor |
| Contexto que lista las mismas causas que la tabla | Nombrar la regla y remitir al escenario |
| Nombre de columna o variable de entorno en un criterio | Nombre del dato como lo ve el actor; lo técnico a las notas aparte |
| Sección de Notas técnicas dentro del ticket | Fuera del ticket; nunca se publican en el tracker, ni como comentario |
| "La respuesta de creación no incluye la contraseña" | Lo que ve el actor: "nadie puede ver la contraseña ni descargar los archivos" |
| "Formato binario DER o texto PEM" | Como lo conoce el actor: "tal como los entrega el SAT"; el formato a las notas aparte |
| Enlace `file:///...` o ruta de archivo en el ticket | Fuera del ticket; en las notas aparte, ruta relativa al repo |
| "Crear endpoint POST /x" como historia | Reescribir hacia el valor del actor, o `Tech enabler` |
| "Botón azul arriba a la derecha" | Acción y resultado |
| Historia de frontend y otra de backend | Un flujo completo por historia |
| Escenario de error inventado para cumplir | Quitarlo |
| Mensaje de error redactado por el agente sin confirmar | Supuesto `por confirmar`, o el mensaje que ya existe en el repo |
