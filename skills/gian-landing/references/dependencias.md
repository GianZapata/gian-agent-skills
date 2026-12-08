# Dependencias

En un proyecto con gestor de paquetes y bundler, los paquetes de esta lista se instalan antes de construir, sin preguntar. La lista es el permiso del usuario para una landing. Ninguno se omite en silencio. Todo lo que no está aquí se pregunta antes.

## Se instalan siempre

| Paquete | Se usa para |
|---|---|
| `embla-carousel`, o su envoltorio del framework | El carrusel de opiniones |
| `lucide`, o `lucide-react` | Todos los iconos. Cada icono se importa por separado. Sin SVG hechos a mano ni emojis |
| `motion` en React, cargada con `LazyMotion`; `gsap` fuera de React. Una sola | Los efectos opcionales elegidos: entradas, ligados al scroll y el protagonista |

Un paquete cuya sección no se monta no se instala.

## Se instala con condición

| Paquete | Se usa para | Condición |
|---|---|---|
| `photoswipe` | Galería con ampliación | Solo si la página lleva galería de fotos reales. Se carga al abrir la primera foto, no con la página |

## Siguen en CSS

Respuesta al cursor y al foco, atenuar vecinos, texto que rueda, grano, tarjetas apiladas, sección fija, acordeón, tipografía, bordes y sombras. Y toda entrada de la portada.

## Prohibidas

- Kits de aparición masiva: `aos`, `wow.js`, `animate.css`.
- Carruseles pesados: `swiper`, `slick`.
- Secuestro o suavizado del scroll.
- Partículas y 3D: `three.js`, `tsparticles`.

Si el usuario pide una, se le dice por qué no va y se propone la de la lista.

## Al instalar

- Se usa el gestor de paquetes del proyecto.
- El nombre exacto de la lista, desde el registro oficial. Nunca un paquete de nombre parecido.
- La versión estable actual, fijada en el lockfile.
- Si un paquete no se puede instalar (sin red, sin permiso, conflicto), se dice en ese momento, se sigue con la alternativa nativa de `efectos.md` y queda en el reporte.
- Un paquete instalado se usa. El que al cierre no tiene ningún uso se desinstala.
- Una librería no cambia las reglas: primer pintado, `prefers-reduced-motion`, tres opcionales con un protagonista y la lista de lo que delata a una página hecha por IA siguen igual.
- El carrusel conserva flechas, puntos, teclado y deslizamiento, sin avance automático.
- El cierre declara cada paquete instalado, para qué se usa y cuánto pesa en el build.
