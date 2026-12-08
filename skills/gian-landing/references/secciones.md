# Secciones y movimiento

Estructura base. El orden se puede ajustar al negocio. Una sección sin datos no se monta.

| # | Sección | Contenido | Composición | Fondo |
|---|---|---|---|---|
| 1 | Encabezado | Nombre, anclas (solo escritorio), llamar y acción principal | Fijo. Transparente sobre la portada, sólido al bajar. Una fila en móvil | — |
| 2 | Portada | Giro y lugar en el título, una frase, dos acciones con la prueba al lado, franja de datos vivos | Foto a pantalla completa con degradado. Texto en la zona calma de la foto | Foto |
| 3 | Servicios | Nombre, una línea escrita desde el síntoma y foto por servicio | Tarjetas con foto. Al tocar, abre el contacto con el mensaje de ese servicio | Claro |
| 4 | Opiniones | Reseñas y calificación con su fuente | Carrusel. Empieza antes de la mitad de la página | Oscuro o color |
| 5 | Visítanos | Horario por rangos de días iguales, con hoy resaltado, dirección, mapa, cómo llegar | Horario compacto junto al mapa, en una sola sección | Claro |
| 6 | Franja de contacto | Una frase y una acción | A todo el ancho, con foto o campo de color | Foto o acento |
| 7 | Pie | Nombre y una línea de datos. No repite lo que ya aparece dos veces | Compacto | Oscuro |
| 8 | Botón flotante | Acción principal | Aparece después de la portada. No tapa texto ni el pie | — |

## Datos vivos de la portada

- Estado abierto o cerrado, calculado en el cliente con la zona horaria del negocio.
- Calificación y número de reseñas, con su fuente.
- Dirección con enlace a cómo llegar.

El horario completo se lee también sin JavaScript.

## Movimiento

| Momento | Efecto | Regla |
|---|---|---|
| Carga | Título, frase, acciones y franja entran escalonados. La foto se asienta con un acercamiento leve | Una vez |
| Al bajar | Cada grupo aparece con desvanecido y desplazamiento corto | Una vez por grupo, con `IntersectionObserver` o CSS |
| Cursor, foco, toque | La foto de la tarjeta se acerca y aparece la acción | Mismo efecto en foco de teclado |
| Encabezado | Cambia de transparente a sólido | Transición corta |
| Carrusel | `scroll-snap`, flechas, teclado | Sin avance automático |

Con `prefers-reduced-motion` no corre ninguno y el contenido queda visible.

## Móvil

- La portada usa su propio recorte vertical, no el horizontal ampliado.
- Las acciones de la portada van una debajo de otra, a todo el ancho.
- Las rejillas se comprueban también justo debajo de cada breakpoint.
