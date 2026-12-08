# Efectos

Catálogo de movimiento y acabado. Toda landing lleva los de base y elige de los opcionales. Un efecto existe para guiar la vista hacia la oferta o para responder a una acción; el que no hace ninguna de las dos cosas se quita.

## Reglas comunes

- Sin dependencias nuevas sin aprobación: CSS, `IntersectionObserver`, `scroll-snap` y `<dialog>` nativo cubren este catálogo.
- Solo se animan `transform` y `opacity`. Nada que mueva el layout.
- Duraciones: 150 a 200 ms en respuesta al cursor o al toque; 500 a 700 ms en entradas. Curva de salida suave (`cubic-bezier(0.22, 1, 0.36, 1)`). Sin rebote ni elástico.
- Escalonado entre elementos de un grupo: 60 a 120 ms.
- Todo efecto de cursor tiene su equivalente en foco de teclado y en toque.
- Con `prefers-reduced-motion` no corre ninguno y el contenido queda visible.

## Base: van siempre

| Efecto | Dónde | Cómo |
|---|---|---|
| Entrada escalonada | Portada | Título, frase, acciones y franja de datos entran uno tras otro, una vez |
| Foto que se asienta | Portada | La imagen pasa de 1.06 a 1 de escala en 1.5 a 2 s |
| Degradado sobre foto | Portada, franja de contacto | Velo oscuro donde va el texto, más sombra suave en el título |
| Encabezado que cambia | Encabezado | Transparente sobre la portada; sólido, con desenfoque y sombra, al bajar |
| Aparición al bajar | Cada sección | Desvanecido con 16 a 24 px de desplazamiento, una vez, aplicado al grupo |
| Tarjeta viva | Servicios | La foto se acerca (1.04 a 1.06), la tarjeta se eleva con sombra y la flecha de la acción avanza |
| Botón con respuesta | Todos los botones | Transición de color y escala 0.98 al presionar |
| Botón flotante | Acción principal | Entra con desvanecido después de la portada. No tapa texto ni el pie |
| Carrusel | Opiniones | `scroll-snap`, flechas, puntos, teclado y deslizamiento. Sin avance automático |
| Sombra en imagen | Tarjetas y fotos sueltas | Sombra suave y esquinas iguales en toda la página |

## Opcionales: tres como máximo

Uno de los tres es el protagonista de la página. Los demás lo acompañan sin competir.

| Efecto | Dónde | Condición |
|---|---|---|
| Parallax ligero | Foto de portada o de la franja de contacto | La foto se desplaza como máximo un 10 % de su alto. Con animación ligada al scroll en CSS, dentro de `@supports`; sin soporte, la foto queda fija |
| Revelado con máscara | Una imagen grande | La imagen se descubre con `clip-path` al entrar en pantalla, una vez |
| Sección fija | Servicios o proceso | Un lado queda fijo mientras el otro avanza. Solo en escritorio |
| Foto que cambia con la lista | Servicios en escritorio | Al pasar o enfocar un servicio cambia la foto grande. En móvil cada servicio lleva su foto |
| Cifra que cuenta | Calificación o cifras del negocio | Cuenta hasta el valor al entrar en pantalla, una vez. Nunca hacia una cifra inventada sin marcar |
| Trazo bajo el título | Un título por página | Una línea del color de acento se dibuja al entrar |
| Acordeón | Preguntas frecuentes | Abre y cierra con transición; usable con teclado |
| Galería con ampliación | Trabajos del negocio | Solo con fotos reales. `<dialog>` nativo, cierre con Escape y foco devuelto |
| Antes y después | Trabajos del negocio | Solo con fotos reales del mismo trabajo |

## Lo que delata a una página hecha por IA

No se usa nada de esta lista.

- El mismo desvanecido en cada bloque, o todo moviéndose a la vez.
- Degradados morados o azules, brillos de neón, manchas de color difusas.
- Vidrio esmerilado en todas las tarjetas. Se admite en un solo lugar, como la franja de la portada.
- Portada centrada con una pastilla encima y dos botones debajo.
- Fila de tres tarjetas iguales con un icono dentro de un círculo.
- Emojis como iconos.
- Todas las tarjetas con la misma esquina muy redonda y la misma sombra grande.
- Frases que sirven para cualquier negocio: «soluciones integrales», «calidad y confianza», «tu mejor opción».
- Imágenes con manos deformes, herramientas imposibles o texto ilegible.
- Carrusel que avanza solo, scroll secuestrado, cursor con estela, partículas.
- Rebote o elástico en las animaciones, y entradas de más de 800 ms.

Lo que hace que se vea hecha a mano es lo específico: el nombre de la colonia, el dato vivo de si está abierto, fotos del oficio, un solo color de acento y un solo efecto protagonista.
