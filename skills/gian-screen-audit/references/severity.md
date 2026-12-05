# Severidad

Cada hallazgo lleva una sola. Ante la duda entre dos, la menor.

## Bloqueante

- La pantalla no carga.
- La acción principal falla.
- 5xx en el flujo principal.

## Alta

- Una acción lleva a otro lugar, o el filtro que anuncia no se aplica.
- Datos inconsistentes entre bloques de la misma pantalla.
- R15: un paso contradice a otro en un flujo que dispara algo fuera del sistema.
- R14: confirmación a ciegas de un envío masivo.
- R9 cuando el dato es un secreto (token, clave).
- Control sin efecto visible.
- A: foco invisible o control sin nombre accesible en una acción principal.
- Bug que rompe la pantalla.

## Media

- R1, R2, R8, R13.
- D2, D4, D6.
- D3 cuando empuja la acción principal bajo el primer pantallazo a 1440.
- R10 sin verificación en vivo o sin estado de ocupado.
- R11: texto, adorno o etiqueta pegados al control.
- R12 cuando el control deja entrar un dato mal formado.
- R14 en una acción sobre un solo destinatario.
- R15 de texto: singular y plural, filas sin agrupar.
- E: estado de error ausente, o estado vacío o de error sin mensaje útil.
- Texto cortado o encimado.
- Bug de consola que no rompe la pantalla.
- Contraste WCAG insuficiente en texto, o series de un gráfico que no se distinguen.
- V3, V5.
- A: modal que no atrapa el foco o no cierra con Escape; orden de tab que no sigue el visual.

## Baja

- R3, R4, R5, R6, R7.
- D1, D3, D5, D7.
- V1, V2, V4.
- Contraste insuficiente en adorno o borde.
- R9 que no es un secreto.
- El resto de R10, R11 y R12.
- C.
- E: estado vacío sin guía.
- El resto de A.
- Desviaciones menores del sistema de diseño.

## Ajustes

- Un hallazgo de densidad que obliga a hacer scroll para llegar a la acción principal a 1440 sube un nivel.
- Un hallazgo que se repite en cinco pantallas o más por el mismo componente sube un nivel, una sola vez.
