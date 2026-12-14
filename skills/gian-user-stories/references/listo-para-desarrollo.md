# Listo para desarrollo

Sirve dos veces: el grill termina cuando todo pasa, y el autoexamen la recorre antes de entregar.

## Lista

- [ ] El actor es un rol concreto que existe en el sistema o en el glosario.
- [ ] El "Para" es un beneficio, no la misma acción reescrita.
- [ ] Cada regla de negocio tiene un escenario que la prueba.
- [ ] Cada "Entonces" se puede verificar sin interpretar: un dato, un estado, un mensaje, un cambio visible.
- [ ] Ningún número, límite, mensaje o permiso salió de la nada. Si no se confirmó, está en Supuestos con `por confirmar`.
- [ ] Fuera de alcance nombra al menos lo que alguien podría asumir que va incluido.
- [ ] Si cambia algo existente, Comportamiento actual dice qué pasa hoy.
- [ ] No hay escenarios de relleno ni secciones vacías.
- [ ] Tiene 7 escenarios o menos y un solo flujo independiente.

## INVEST

| Letra | Pregunta | Si falla |
| --- | --- | --- |
| Independiente | ¿Se entrega sin esperar otra historia del mismo lote? | Reordenar o fusionar |
| Negociable | ¿Deja el cómo abierto? | Mover el cómo a Notas técnicas |
| Valiosa | ¿El actor nota algo al terminar? | Rotular `Tech enabler` o fusionar |
| Estimable | ¿Quien la lea sabe qué tocar? | Grill o leer el repo |
| Pequeña | ¿Cabe en una iteración? | `division.md` |
| Testeable | ¿Cada escenario tiene resultado verificable? | Reescribir el "Entonces" |

## Antipatrones

| Antipatrón | Corrección |
| --- | --- |
| "Como usuario" | Rol concreto |
| "Rápido", "fácil", "intuitivo" | Número o pasos confirmados, o Supuesto `por confirmar` |
| "Crear endpoint POST /x" como historia | Reescribir hacia el valor del actor, o `Tech enabler` |
| "Botón azul arriba a la derecha" | Acción y resultado |
| Historia de frontend y otra de backend | Un flujo completo por historia |
| Escenario de error inventado para cumplir | Quitarlo |
| Mensaje de error redactado por el agente sin confirmar | Supuesto `por confirmar`, o el mensaje que ya existe en el repo |
