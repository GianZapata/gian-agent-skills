# Dependencias

CSS nativo primero. Una librería entra solo cuando mejora el tacto, la accesibilidad o la compatibilidad en móvil de algo que la página sí necesita.

La lista preaprobada es el permiso del usuario para instalar esos paquetes en una landing, sin preguntar. Todo lo demás sigue la regla de dependencias del host y se pregunta antes.

## Siempre sin librería

Respuesta al cursor y al foco, atenuar vecinos, texto que rueda, grano, tarjetas apiladas, sección fija, acordeón, barra de progreso, encuadre y parallax ligados al scroll, tipografía, bordes y sombras.

## Lista preaprobada

| Paquete | Para qué | Condición |
|---|---|---|
| `embla-carousel`, o su envoltorio del framework | Carrusel de opiniones | Cuando el carrusel necesita arrastre con cursor o bucle, o el de `scroll-snap` falla en un navegador comprobado. Si no, `scroll-snap` nativo |
| `lucide`, o `lucide-react` | Iconos | Cuando la página usa más iconos de los que conviene mantener a mano. Cada icono se importa por separado |
| `photoswipe` | Galería con ampliación | Solo con galería de fotos reales. Se carga al abrir la primera foto, no con la página |
| `motion` o `gsap`, una sola | Efecto protagonista | Solo cuando el protagonista no se sostiene en CSS: texto partido por líneas, transición de layout entre fotos o avance fino ligado al scroll. `motion` en React, cargada con `LazyMotion`; `gsap` fuera de React o si hace falta una línea de tiempo |

## Prohibidas

- Kits de aparición masiva: `aos`, `wow.js`, `animate.css`.
- Carruseles pesados: `swiper`, `slick`.
- Secuestro o suavizado del scroll.
- Partículas y 3D: `three.js`, `tsparticles`.

Si el usuario pide una, se le dice por qué no va y se propone la de la lista.

## Al instalar

- Solo en un proyecto que ya tiene gestor de paquetes y bundler. Se usa el gestor del proyecto.
- El nombre exacto de la lista, desde el registro oficial. Nunca un paquete de nombre parecido.
- La versión estable actual, fijada en el lockfile.
- Una librería no cambia las reglas: primer pintado, `prefers-reduced-motion`, tres opcionales con un protagonista y la lista de lo que delata a una página hecha por IA siguen igual. La portada no depende de ninguna.
- El carrusel con librería conserva flechas, puntos, teclado y deslizamiento, sin avance automático.
- El cierre declara cada paquete instalado, para qué y cuánto pesa en el build.
