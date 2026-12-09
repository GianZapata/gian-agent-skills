# Efectos

Catálogo de movimiento y acabado. Toda landing lleva los de base y elige hasta cinco opcionales de movimiento. Un efecto existe para guiar la vista hacia la oferta o para responder a una acción; el que no hace ninguna de las dos cosas se quita.

## Reglas comunes

- Los efectos de base y los de cursor y foco van en CSS. Los opcionales de entrada fuera de la portada y los ligados al scroll usan la librería de movimiento de `dependencias.md`; donde no esté instalada, el CSS que indica cada fila.
- Solo se animan `transform`, `opacity` y `clip-path`. La única excepción es la altura del acordeón. Nada más mueve el layout.
- Duraciones: 150 a 200 ms en respuesta al cursor o al toque; 500 a 700 ms en entradas. Curva de salida suave (`cubic-bezier(0.22, 1, 0.36, 1)`). Sin rebote ni elástico.
- Escalonado entre elementos de un grupo: 60 a 120 ms.
- Todo efecto de cursor tiene su equivalente en foco de teclado. El que solo tiene sentido con cursor va dentro de `@media (hover: hover)`.
- Lo que depende de soporte reciente va dentro de `@supports` o tras comprobarlo en JavaScript. Sin soporte, el contenido queda visible y estático.
- Con `prefers-reduced-motion` no corre ninguno y el contenido queda visible.

## Primer pintado

- La imagen principal de la portada se pinta completa en el primer pintado. Nunca arranca en opacidad 0 ni espera a JavaScript.
- El `h1` está en el HTML inicial. No queda oculto a la espera de hidratación ni de `IntersectionObserver`.
- Si el `h1` lleva una entrada, es solo CSS, arranca en el primer pintado y termina en 700 ms como máximo.
- Ninguna entrada de la portada depende de JavaScript, aunque haya una librería de movimiento instalada.

## Base: van siempre

Son funcionales. Ninguno es una entrada animada.

| Efecto | Dónde | Cómo |
|---|---|---|
| Velo sobre foto | Portada, franja de contacto | Degradado oscuro donde va el texto, con contraste AA |
| Encabezado que cambia | Encabezado | Transparente sobre la portada; sólido al bajar |
| Respuesta al presionar | Botones, enlaces de acción y tarjetas clicables | Cambio de color y escala 0.98, igual con cursor, foco y toque |
| Carrusel accesible | Opiniones | Con la librería de carrusel de `dependencias.md`; donde no esté instalada, `scroll-snap` nativo. Flechas, puntos, teclado y deslizamiento. Sin avance automático |
| Botón flotante | Acción principal | Aparece al salir la portada y se oculta al entrar la franja de contacto o el pie, con `IntersectionObserver`. No tapa texto |
| Bordes y sombras | Tarjetas y fotos | Un solo tratamiento en toda la página: borde fino de 1 px o sombra suave, y la misma esquina |

## Opcionales de movimiento: cinco como máximo

Uno es el protagonista de la página. Los demás lo acompañan sin competir. Se eligen por el giro y por lo que la página necesita destacar.

### Entradas

| Efecto | Dónde | Condición |
|---|---|---|
| Entrada escalonada | Portada | Frase, acciones y franja de datos entran uno tras otro, una vez. Cumple Primer pintado |
| Revelado por línea | `h1` | Cada línea sube de `translateY(100%)` a `0` dentro de un contenedor con `overflow: hidden`, en 550 ms. Las líneas se fijan en el marcado; si no, el título se revela como un solo bloque |
| Foto que se asienta | Portada | La imagen pasa de 1.06 a 1 de escala en 1.5 a 2 s, siempre con opacidad completa |
| Aparición al bajar | Secciones | Desvanecido con 16 a 24 px de desplazamiento, una vez, aplicado al grupo. Nunca a cada bloque |
| Revelado con máscara | Una imagen grande | La imagen se descubre con `clip-path` al entrar en pantalla, una vez |

### Ligados al scroll

| Efecto | Dónde | Condición |
|---|---|---|
| Parallax ligero | Foto de portada o de la franja de contacto | La foto se desplaza como máximo un 10 % de su alto. Dentro de `@supports (animation-timeline: view())` |
| Encuadre al bajar | Foto destacada o franja de contacto | La imagen pasa de `scale(0.94)` al ancho completo mientras entra. Dentro de `@supports (animation-timeline: view())` |
| Tarjetas apiladas | Proceso, o servicios en móvil | Cada tarjeta queda fija con `position: sticky` y un desfase, y la siguiente la cubre |
| Sección fija | Servicios o proceso | Un lado queda fijo mientras el otro avanza. Solo en escritorio |
| Barra de progreso | Borde del encabezado | Línea de 1 a 2 px que avanza con `animation-timeline: scroll()`. Sin soporte, no se muestra |

### Cursor y foco

| Efecto | Dónde | Condición |
|---|---|---|
| Tarjeta viva | Servicios con foto | La foto se acerca (1.04 a 1.06) y la flecha de la acción avanza |
| Atenuar vecinos | Listas de servicios | Con `:has(:hover)` y `:has(:focus-visible)`, las demás filas bajan a `opacity: 0.55`. Solo con cursor o teclado |
| Texto que rueda | Acción principal | El texto sale hacia arriba y entra su copia desde abajo, en 180 ms, igual en foco. La copia lleva `aria-hidden` |
| Foto que cambia con la lista | Servicios en escritorio | Al pasar o enfocar un servicio cambia la foto grande, con `document.startViewTransition`; sin soporte, cruce de opacidad. En móvil no aplica |

### Contenido

| Efecto | Dónde | Condición |
|---|---|---|
| Cifra que cuenta | Calificación o cifras del negocio | Cuenta hasta el valor al entrar en pantalla, una vez. Nunca hacia una cifra inventada sin marcar |
| Trazo bajo el título | Un título por página | Una línea del color de acento se dibuja al entrar |
| Cinta continua | Colonias que atiende, marcas o certificaciones | Solo con datos reales. Bordes difuminados con `mask-image`. Se detiene con `:hover` y `:focus-within`. La copia que la hace continua lleva `aria-hidden` |

## Acabados y UI condicional

No cuentan dentro del máximo de cinco opcionales. Se usan solo cuando el contenido o el fondo lo piden.

| Efecto | Dónde | Condición |
|---|---|---|
| Acordeón | Preguntas frecuentes | `<details>` nativo. Altura animada con `interpolate-size: allow-keywords` y `::details-content` donde haya soporte; sin él, abre sin transición. Con botón y región propios, rejilla de `0fr` a `1fr` |
| Galería con ampliación | Trabajos del negocio | Solo con fotos reales. Con la librería de galería de `dependencias.md`; donde no esté instalada, `<dialog>` nativo. Cierre con Escape y foco devuelto |
| Antes y después | Trabajos del negocio | Solo con fotos reales del mismo trabajo |
| Grano | Fondos oscuros o planos | Filtro SVG `feTurbulence` estático, entre 2 y 4 % de opacidad |
| Pulso de estado | Indicador «abierto» de la portada | Un pulso cada 2.5 s, sin brillo. Solo mientras está abierto |

## Lo que delata a una página hecha por IA

No se usa nada de esta lista.

- El mismo desvanecido en cada bloque, o todo moviéndose a la vez.
- Degradados morados o azules, brillos de neón, manchas de color difusas.
- Vidrio esmerilado en todas las tarjetas. Se admite en un solo lugar, como la franja de la portada.
- Portada centrada con una pastilla encima y dos botones debajo.
- Píldoras y etiquetas genéricas encima de cada bloque.
- Fila de tres tarjetas iguales con un icono dentro de un círculo.
- Rejillas tipo bento de relleno, con iconos sueltos o métricas inventadas, en un negocio local.
- Emojis como iconos.
- La misma sombra grande y la misma esquina muy redonda en todo. Se prefiere un borde fino de 1 px mezclado con `color-mix`.
- Titulares grandes en una sans geométrica sin ajustar: sin tracking negativo (de -0.02em a -0.04em) y sin interlineado cerrado (de 0.95 a 1.1).
- Frases que sirven para cualquier negocio: «soluciones integrales», «calidad y confianza», «tu mejor opción».
- Imágenes con manos deformes, herramientas imposibles o texto ilegible.
- Fotos con acabado de estudio perfecto para un oficio local.
- Carrusel que avanza solo, scroll secuestrado, cursor con estela, partículas.
- Rebote o elástico en las animaciones, y entradas de más de 800 ms.

Lo que hace que se vea hecha a mano es lo específico: el nombre de la colonia, el dato vivo de si está abierto, fotos del oficio, un solo color de acento y un solo efecto protagonista.
