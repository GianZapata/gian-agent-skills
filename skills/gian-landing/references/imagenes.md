# Imágenes

Se resuelven antes de construir. La estructura base fija los espacios y sus medidas, así que el plan sale de la ficha.

## Plan de imágenes

Después de la ficha, el agente:

1. Revisa qué imágenes existen: las que trae la ficha y las que ya están en la carpeta de imágenes del proyecto.
2. Escribe en una línea lo que entendió (giro, lugar, servicios) y lista los espacios: portada (escritorio y móvil), una imagen por servicio, franja de contacto y compartir. Marca cuáles existen y cuáles faltan.
3. Si tiene una herramienta de generación de imágenes en la sesión, genera las que faltan sin preguntar: una sola línea de estilo, la medida de la tabla, y cada archivo en la carpeta de imágenes con el nombre del espacio.
4. Revisa cada imagen generada. Si no llega a la medida, trae texto legible, un logotipo o un defecto visible, la genera de nuevo una vez.
5. Si no puede generar, o una imagen sigue sin cumplir, entrega el prompt de la sección Prompt ya lleno para esos espacios y para hasta recibirlas.

Toda imagen generada o de banco se anota en `PENDIENTES.md` como imagen a reemplazar por una foto real del negocio.

## Fuentes, en orden

1. Fotos del propio negocio. Confirmar con el dueño que son suyas antes de publicar.
2. Banco de licencia libre con uso comercial. Anotar URL, autor y licencia en `PENDIENTES.md`.
3. Generadas, para lo que no aparezca en las dos anteriores.

No se toman imágenes de un buscador. Una imagen de banco o generada ambienta: no muestra fachadas, rótulos, logotipos, placas, texto legible ni caras en primer plano.

## Medidas

| Espacio | Proporción | Mínimo | Encuadre |
|---|---|---|---|
| Portada, escritorio | 16:9 | 2400 × 1350 | Zona calma y oscura donde va el texto. Sujeto en el lado opuesto |
| Portada, móvil | 4:5 | 1200 × 1500 | Sujeto en la mitad superior. Texto abajo |
| Servicio, una por servicio | 4:3 | 1200 × 900 | Primer plano del trabajo de ese servicio |
| Franja de contacto | 21:9 | 2400 × 1030 | Textura o detalle, sin sujeto central |
| Compartir | 1.91:1 | 1200 × 630 | Legible en miniatura |

Una imagen por debajo del mínimo es relleno y se declara así.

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
- `width` y `height` declarados. La portada carga con prioridad alta; el resto, diferida.
- `alt` que describe lo que se ve. Vacío si la imagen solo ambienta.
