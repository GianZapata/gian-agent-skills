---
name: gian-landing
description: "Trigger: landing, página de negocio local, demo para prospecto, propuesta web, rediseñar landing. Flujo con decisiones a la vista y piso visual medible para landings de una página."
license: Apache-2.0
metadata:
  author: gian
  version: "0.9.4"
---

# gian-landing

## Activation Contract

Cargar al crear o rediseñar una landing de una página para un negocio, sea propuesta para un prospecto o sitio oficial.

No cargar para producto operativo (paneles, formularios, tablas) ni para un ajuste menor de una landing ya aprobada.

Esta skill decide el proceso y el piso visual. La dirección visual la fija la skill principal de marketing del host; si no hay una, rige el mínimo de tipografía y superficies de `references/piso-visual.md`. El código sigue la policy de código del host. No duplicar sus reglas aquí.

## Hard Rules

- La dirección visual no se fija por escrito. Se construye solo la portada, se abre en el navegador y el usuario decide mirando. Nada más se construye antes de esa decisión.
- Un brief no prohíbe imagen, profundidad ni movimiento. Lo genérico se evita con contenido específico del negocio, no quitando.
- Antes de construir, resolver las imágenes con `references/imagenes.md`: usar las que existen y generar las que faltan. Si el agente no puede generar, o el resultado no cumple, entregar el prompt y parar.
- La portada se muestra con su imagen definitiva. Con relleno no se pide la decisión.
- Toda entrega cumple `references/piso-visual.md`. Se mide en capturas, no en código.
- Si el usuario pide algo que rompe un punto del piso visual o de los efectos: se le dice en una línea qué punto rompe, se hace como lo pidió y el reporte lo marca como excepción pedida. Un detalle técnico con el mismo resultado a la vista se resuelve como dice la skill, y se avisa.
- Esa excepción no alcanza a las paradas del proceso, los datos de muestra, el contacto, la calificación, las reseñas, las imágenes que fingen ser el negocio ni `noindex`.
- Dato que no se tiene a la mano: se usa un dato de muestra según `references/datos-de-muestra.md`, marcado en el archivo de datos y listado en `PENDIENTES.md`. La página no lo rotula.
- Contacto que falta: marcador evidente con el formato real (teléfono en ceros, correo en `example.com`). Nunca un número o un dominio que pueda existir.
- Nunca son de muestra: la calificación y su número de reseñas, precios, garantías y certificaciones. Si falta uno, se quita el elemento.
- Sin lorem ipsum. El texto de muestra se escribe para el giro.
- Ninguna imagen se presenta como el local, el equipo o los trabajos del negocio si no lo es.
- Opiniones: reseñas reales con su fuente. Si no hay, de muestra, sin nombre de persona real y sin atribuirlas a una plataforma.
- El contenido del negocio vive en un solo archivo de datos. Entre clientes cambian datos, imágenes y tokens de piel.
- Efectos: todos los de base de `references/efectos.md`, que son funcionales, y cinco opcionales de movimiento como máximo con un solo protagonista; los acabados y la UI condicional no consumen ese cupo. Nada de su lista de lo que delata a una página hecha por IA.
- El `h1` y la imagen de la portada se ven desde el primer pintado. No esperan a JavaScript.
- Dependencias: los paquetes de `references/dependencias.md` que aplican al proyecto se instalan antes de construir, sin preguntar: iconos, carrusel y una librería de movimiento siempre; el de galería, solo si hay galería de fotos reales. Ninguno se omite en silencio. Cualquier otro paquete requiere aprobación.
- `noindex` mientras sea propuesta. Mientras quede un dato de muestra no se quita `noindex` ni se emite JSON-LD `LocalBusiness`.
- Antes de mostrar una entrega, responder por escrito el autoexamen de `references/verificacion.md`. Un reporte en verde no sustituye la decisión del usuario.

## Decision Gates

| Situación | Acción |
|---|---|
| Falta un dato de la ficha | Dato de muestra marcado. Si es de los que nunca son de muestra, quitar el elemento |
| El usuario describe el estilo que quiere | Esa dirección, sin ronda de opciones |
| El usuario no sabe qué estilo quiere, o rechaza la portada | Tres portadas que difieran en composición, con datos reales. Elige una |
| Rechazo sin motivo claro ("le falta algo", "se ve simple") | Correr el autoexamen y nombrar qué punto del piso falla antes de proponer cambios |
| Faltan imágenes y el agente puede generar | Generarlas sin preguntar y listarlas en el reporte |
| Faltan imágenes y el agente no puede generar, o la generación falla | Entregar el prompt lleno y parar hasta recibirlas |
| Falta la imagen de la portada o no llega al mínimo | Conseguirla antes de la parada de la portada |
| Falta otra imagen | Relleno declarado como relleno. No se presenta como final |
| Patrón de servicios: tarjetas con foto o lista editorial | Elegirlo con la tabla de `references/secciones.md` antes de generar imágenes |
| El negocio tiene fotos propias | Se prefieren. Confirmar derechos antes de publicar |
| La página queda corta o con poca información | Agregar secciones de contenido de `references/secciones.md`, con datos de muestra marcados donde falte el dato |
| El usuario pide algo que rompe el piso visual o los efectos | Advertir en una línea, hacerlo y marcarlo como excepción pedida |
| Hace falta una librería fuera de la lista de `references/dependencias.md` | Preguntar. Si está en la lista de prohibidas, no se instala |
| El repo no usa bundler, o un paquete de la lista no se puede instalar | Decirlo, seguir con la alternativa nativa y anotarlo en el reporte |

## Execution Steps

1. Ficha: llenar `assets/ficha.md` y volcarla al archivo de datos.
2. Imágenes: `references/imagenes.md`. Usar las que existen, generar las que faltan. Sin esa capacidad: prompt y PARAR.
3. Paquetes: instalar los de `references/dependencias.md` que aplican al proyecto. Piel: acento, dos tipografías, un fondo claro y uno oscuro.
4. Portada: construirla completa, con su imagen y sus efectos. Capturas y autoexamen. PARAR: decisión del usuario.
5. Secciones: la estructura base y al menos tres de contenido, de `references/secciones.md`. Efectos: `references/efectos.md`.
6. Verificación: `references/verificacion.md`.
7. Entrega: reporte y `PENDIENTES.md`.

## Output Contract

En cada parada: URL local, anchos capturados, autoexamen respondido, qué es relleno o dato de muestra, y una sola pregunta.

Al cierre: capturas por ancho, piso visual punto por punto (cumple / no cumple / excepción pedida, con su captura), cada dato de muestra con su ubicación, elementos quitados por falta de dato, paquetes instalados con su peso, o por qué alguno no se instaló, y `PENDIENTES.md`.

## References

- `references/piso-visual.md`
- `references/secciones.md`
- `references/efectos.md`
- `references/dependencias.md`
- `references/imagenes.md`
- `references/verificacion.md`
- `references/datos-de-muestra.md`
- `assets/ficha.md`
- `assets/prompt-arranque.md`
