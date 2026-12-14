# Dividir

## Cuándo

- Más de 7 escenarios, contando cada esquema como uno.
- Más de un flujo que el actor podría usar por separado.
- Varios actores con objetivos distintos. El mismo comportamiento por otro rol o canal no divide: columna `actor` o `canal`.
- El grill abre decisiones que solo afectan a una parte.

## Cómo

Cada historia resultante entrega valor sola y atraviesa todas las capas que necesita. Nunca una historia por capa (pantalla, API, base de datos).

| Patrón | Ejemplo |
| --- | --- |
| Por variante del flujo | Pago con tarjeta; después, pago con transferencia |
| Por regla de negocio | Descuento fijo; después, descuento por volumen |
| Por actor | El cliente solicita; después, el supervisor aprueba |
| Simple primero | Alta con campos obligatorios; después, adjuntos |
| Por dato o tipo | Exportar pedidos; después, exportar devoluciones |
| Operación por operación | Crear; después, editar; después, cancelar |
| Camino principal y excepciones | Caso válido; después, reintentos y conflictos |

## Orden

1. La primera historia es el flujo más corto que ya sirve de punta a punta. Guardar un dato que todavía nadie usa no es punta a punta: juntarlo con el primer uso o, si no cabe, decirlo en el valor de esa historia.
2. Las siguientes agregan variantes, reglas o actores.
3. Si una depende de otra, se dice en Dependencias, también cuando solo la menciona (por ejemplo, manda al actor a una pantalla que crea otra historia). Si todas dependen entre sí, la división está mal.
