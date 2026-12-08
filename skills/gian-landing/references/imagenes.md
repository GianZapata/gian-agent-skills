# Imágenes

Se resuelven antes de construir. La estructura base fija los espacios y sus medidas, así que el plan sale de la ficha.

## Plan de imágenes

Después de la ficha, el agente:

1. Revisa qué imágenes existen: las que trae la ficha y las que ya están en la carpeta de imágenes del proyecto.
2. Escribe en una línea lo que entendió (giro, lugar, servicios) y elige el patrón de servicios de `secciones.md`.
3. Lista los espacios: portada (escritorio y móvil), servicios según el patrón (una imagen por servicio, o una sola foto del oficio en la lista editorial), franja de contacto y compartir. Marca cuáles existen y cuáles faltan.
4. Si tiene una herramienta de generación de imágenes en la sesión, genera las que faltan sin preguntar: una sola línea de estilo, la medida de la tabla, y cada archivo en la carpeta de imágenes con el nombre del espacio.
5. Revisa cada imagen generada. Si no llega a la medida, trae texto legible, un logotipo o un defecto visible, la genera de nuevo una vez.
6. Si no puede generar, o una imagen sigue sin cumplir, entrega el prompt de la sección Prompt ya lleno para esos espacios y para hasta recibirlas.

Toda imagen generada o de banco se anota en `PENDIENTES.md` como imagen a reemplazar por una foto real del negocio.

## Fuentes, en orden

1. Fotos del propio negocio. Confirmar con el dueño que son suyas antes de publicar.
2. Banco de licencia libre con uso comercial. Anotar URL, autor y licencia en `PENDIENTES.md`.
3. Generadas, para lo que no aparezca en las dos anteriores.

Una imagen del local que el usuario pide y no existe queda en `PENDIENTES.md` como foto real a pedir al dueño.

No se toman imágenes de un buscador. Una imagen de banco o generada ambienta: no muestra fachadas, rótulos, logotipos, placas, texto legible ni caras en primer plano.

## Medidas

| Espacio | Proporción | Mínimo | Encuadre |
|---|---|---|---|
| Portada, escritorio | 16:9 | 2400 × 1350 | Zona calma y oscura donde va el texto. Sujeto en el lado opuesto |
| Portada, móvil | 4:5 | 1200 × 1500 | Sujeto en la mitad superior. Texto abajo |
| Servicio, una por servicio (tarjetas) | 4:3 | 1200 × 900 | Primer plano del trabajo de ese servicio |
| Servicios, foto única (lista editorial) | 4:5 | 1200 × 1500 | Una escena fuerte del oficio, sin texto encima |
| Franja de contacto | 21:9 | 2400 × 1030 | Textura o detalle, sin sujeto central |
| Compartir | 1.91:1 | 1200 × 630 | Legible en miniatura |

Una imagen por debajo del mínimo es relleno y se declara así.

## Peso

| Espacio | Máximo por archivo servido |
|---|---|
| Portada, franja de contacto y foto única de la lista editorial | 180 KB |
| Servicio en tarjeta | 80 KB |

En WebP o AVIF. Si el WebP no cabe sin defectos visibles, AVIF. Una foto de servicio no se sirve a más de 1200 px de ancho.

## Una sola línea de estilo

Todas comparten luz, paleta, profundidad de campo y grano. La línea se escribe una vez y encabeza el prompt. Si se mezclan fuentes, se aplica el mismo tratamiento de color a todas.

## Prompt

```text
Genera imágenes para la landing de {giro}. {N} opciones por espacio, en un zip con una carpeta por espacio.

ESTILO ÚNICO PARA TODAS
Fotografía documental realista, {luz}, tonos {paleta} con un solo toque de {acento}. Poca profundidad de campo, grano ligero. Sin aspecto de render ni de stock.

ESPACIOS
{nombre} ({proporción}, mínimo {ancho} × {alto}): {qué se ve y dónde queda el espacio para el texto}.

NO INCLUYAS
Fachadas, rótulos, logotipos, placas ni texto legible; caras en primer plano; marcas reconocibles; antes y después.
```

## Entrega en el proyecto

- Formato comprimido del stack (WebP o AVIF), con dos anchos por imagen y `srcset`.
- `width` y `height` declarados.
- La portada lleva `fetchpriority="high"` y no lleva `loading="lazy"`. El resto carga diferido.
- `alt` que describe lo que se ve. Vacío si la imagen solo ambienta.
