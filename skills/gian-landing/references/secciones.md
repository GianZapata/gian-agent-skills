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

## Secciones de contenido

La estructura base sola deja una página corta. Se agregan al menos tres de estas, entre Servicios y la franja de contacto. Cada una contesta una duda que el cliente tiene antes de escribir; ninguna es relleno. Lo que no se tenga a la mano va como muestra marcada, según `datos-de-muestra.md`.

| Sección | Duda que contesta | Contenido | Composición |
|---|---|---|---|
| Cómo trabajamos | Qué pasa cuando llego | Tres o cuatro pasos, del primer mensaje a la entrega | Línea del tiempo: una línea visible une los pasos, y cada paso lleva su nodo con icono y su número grande. Junto a una foto del oficio. En móvil, línea vertical con los nodos a la izquierda |
| Por qué este negocio | Por qué aquí y no en otro | Tres o cuatro razones cortas, cada una con un dato real de la ficha: días que abre, calificación, ubicación | Solo con tres datos reales o más. Con menos, va como franja de cifras de una fila, no como sección. Una palabra en grande no es un dato |
| Preguntas frecuentes | Lo que se pregunta antes de ir | De cuatro a seis preguntas del giro | Acordeón en una columna, con el título a un lado |
| Zona que atiende | Si me queda cerca | Colonias o zonas cercanas a la dirección | Lista corta junto al mapa. Puede ir dentro de Visítanos |
| Galería | Cómo es el lugar y el trabajo | Fotos reales del negocio | Rejilla con ampliación. Solo con fotos reales |

Los pasos, las razones y las respuestas no llevan precios, plazos ni garantías que el negocio no haya dado.

Cada sección de contenido lleva un ancla visual: una foto, una línea del tiempo con iconos, una cifra grande o el mapa. Solo el acordeón de preguntas va sin ella, y no quedan dos secciones de solo texto seguidas.

El icono en el nodo de una línea del tiempo no es la fila de tarjetas con icono que prohíbe `efectos.md`: va unido por la línea y numerado.

El orden recomendado es Servicios, Cómo trabajamos, Opiniones, Por qué este negocio, Preguntas frecuentes, Visítanos. Los fondos siguen alternando y dos secciones seguidas no repiten esqueleto.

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
