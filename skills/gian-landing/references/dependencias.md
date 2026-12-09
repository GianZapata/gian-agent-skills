# Dependencias

El CSS del proyecto, nativo o con Tailwind donde exista, cubre estilos, tipografía, respuesta al cursor y al foco, atenuar vecinos, texto que rueda, tarjetas apiladas, acordeón con `<details>`, grano y pulso de estado. Para eso no se instala nada.

## Lista preaprobada

En un proyecto con gestor de paquetes y bundler, se instala sin preguntar lo que aplica al proyecto. La lista es el permiso del usuario para una landing.

| Paquete | Se instala cuando |
|---|---|
| `lucide`, o el paquete del stack (`lucide-react`) | La página lleva iconos. Cada icono se importa por separado. Sin SVG hechos a mano ni emojis, salvo un logotipo de marca que la librería no traiga |
| `embla-carousel`, o su envoltorio del framework | Existe la sección de opiniones |
| `photoswipe` | Existe una galería de fotos reales que necesita ampliación y zoom táctil. Se carga al abrir la primera foto, no con la página |
| `motion` con `LazyMotion` en React; `gsap` con `ScrollTrigger` fuera de React o si hace falta una línea de tiempo | Siempre. Una sola por landing, nunca las dos. Se usa en los opcionales de entrada fuera de la portada y en los ligados al scroll |

Un paquete que aplica no se omite en silencio: si no se instala, el reporte dice por qué.

Cualquier paquete fuera de esta lista requiere aprobación del usuario.

## Prohibidas

Sin excepción en una landing de negocio local:

- Kits de aparición masiva: `aos`, `wow.js`, `animate.css`.
- Carruseles pesados: `swiper`, `slick`.
- Secuestro o suavizado del scroll.
- Partículas y 3D: `three.js`, `tsparticles`.

Si el usuario pide una, se le dice por qué no va y se propone la de la lista.

## Al instalar

- Se usa el gestor de paquetes del proyecto.
- El nombre exacto de la lista, desde el registro oficial. Nunca un paquete de nombre parecido.
- La versión estable actual, fijada en el lockfile.
- Una librería no cambia las reglas: primer pintado, `prefers-reduced-motion`, cinco opcionales de movimiento con un protagonista y la lista de lo que delata a una página hecha por IA siguen igual.
- El carrusel conserva flechas, puntos, teclado y deslizamiento, sin avance automático.

## Si no se puede instalar

Si el repo no usa bundler, o un paquete no se puede instalar (sin red, sin permiso, conflicto), se avisa en ese momento, se usa la alternativa nativa de `efectos.md` y se anota en el reporte.

## Al cierre

- Cada paquete instalado tiene al menos un uso real. El que no lo tiene se desinstala.
- El reporte declara cada paquete, para qué se usa y su peso aproximado en gzip.
