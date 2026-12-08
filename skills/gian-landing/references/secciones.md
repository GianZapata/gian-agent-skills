# Secciones

Estructura base. El orden se puede ajustar al negocio. Una sección sin datos no se monta.

| # | Sección | Contenido | Composición | Fondo |
|---|---|---|---|---|
| 1 | Encabezado | Nombre, anclas (solo escritorio), llamar y acción principal | Fijo. Transparente sobre la portada, sólido al bajar. Una fila en móvil | — |
| 2 | Portada | Giro y lugar en el título, una frase, dos acciones con la prueba al lado, franja de datos vivos | Foto a pantalla completa con degradado. Texto en la zona calma de la foto. En móvil, `100svh` | Foto |
| 3 | Servicios | Nombre y una línea escrita desde el síntoma | Uno de los dos patrones de abajo. Al tocar, abre el contacto con el mensaje de ese servicio | Claro |
| 4 | Opiniones | Reseñas y calificación con su fuente | Carrusel. Empieza antes de la mitad de la página | Oscuro o color |
| 5 | Visítanos | Horario por rangos de días iguales, con hoy resaltado, dirección, mapa, cómo llegar | Horario compacto junto al mapa, en una sola sección | Claro |
| 6 | Franja de contacto | Una frase y una acción | A todo el ancho, con foto o campo de color | Foto o acento |
| 7 | Pie | Nombre y una línea de datos. No repite lo que ya aparece dos veces | Compacto | Oscuro |
| 8 | Botón flotante | Acción principal | Aparece al salir la portada. Se oculta, con `IntersectionObserver`, al llegar a la franja de contacto o al pie | — |

## Servicios: dos patrones

Se elige en el plan de imágenes, antes de generar.

| Patrón | Cuándo | Cómo |
|---|---|---|
| Tarjetas con foto | Hay fotos reales por servicio, o la imagen del servicio es lo que vende (un platillo, un corte, un producto) | Una foto propia por servicio, con nombre y síntoma |
| Lista editorial | Servicios intangibles (asesoría, trámites, clases), o sin fotos reales cuando la imagen no es lo que vende | Filas numeradas (`01`), nombre y síntoma, flecha al contacto con el mensaje de ese servicio y separadores de 1 px. Al lado, una sola fotografía fuerte del oficio. Admite «Atenuar vecinos» de `efectos.md` |

Sin fotos reales y con servicios que sí se pueden fotografiar, valen los dos: decide el estilo que pidió el usuario. Si no pidió ninguno, lista editorial.

## Datos vivos de la portada

- Estado abierto o cerrado, calculado en el cliente con la zona horaria del negocio.
- Calificación y número de reseñas, con su fuente.
- Dirección con enlace a cómo llegar.

El horario completo se lee también sin JavaScript.

## Movimiento

Los efectos de base, los opcionales y lo que no se usa están en `efectos.md`.

## Móvil

- La portada mide `100svh` y usa su propio recorte vertical, no el horizontal ampliado.
- Las acciones de la portada van una debajo de otra, a todo el ancho.
- Las rejillas se comprueban también justo debajo de cada breakpoint.
