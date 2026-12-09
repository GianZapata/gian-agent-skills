# Verificación

## Autoexamen

Se responde por escrito, mirando capturas, antes de mostrar la portada y antes del cierre. Cada respuesta que incumple el piso se corrige primero.

1. ¿Qué parte del primer viewport es imagen o color? ¿El `h1` y la imagen se ven desde el primer pintado?
2. ¿Cuántos fondos de sección distintos hay? ¿Hay tres secciones seguidas iguales? ¿Alguno es blanco o negro puro?
3. ¿Qué patrón de servicios se eligió y por qué? Con tarjetas, ¿cuántas imágenes distintas hay y cuántos servicios?
4. ¿Alguna fila deja más de un tercio vacío en algún ancho? Decir cuál y en qué ancho.
5. ¿Qué dos secciones se parecen más? ¿Comparten esqueleto, en escritorio o en móvil?
6. ¿Están todos los efectos de base? ¿Cuáles opcionales de movimiento se eligieron, cinco como máximo, y cuál es el protagonista? Los acabados y la UI condicional no consumen ese cupo. ¿Alguna entrada se aplica a cada bloque?
7. ¿Aparece algo de la lista de lo que delata a una página hecha por IA?
8. ¿Dónde está la prueba respecto a la acción principal? ¿En qué punto de la página empiezan las opiniones?
9. ¿Qué dato aparece completo más de dos veces? ¿Hay filas idénticas sin agrupar?
10. ¿Cada servicio dice qué problema resuelve con palabras del cliente?
11. ¿Cuántas secciones de contenido hay además de la base, qué duda del cliente contesta cada una y cuál es su ancla visual? ¿Cuántas pantallas seguidas de solo texto hay en móvil?
12. ¿Qué es relleno o dato de muestra?
13. Si el usuario dijera "le falta algo", ¿qué sería? Corregirlo antes de mostrar.

## Capturas

Página completa a 375, 768, 1024 y 1440 px, y en el ancho en que el usuario la está viendo. Se guardan en el proyecto. Tests o build en verde no cuentan como haber visto la página.

## Comprobaciones

- Funcionan llamar, mensaje, correo y cómo llegar, probados con un clic real.
- El enlace de mensajería de cada servicio abre con el texto de ese servicio, codificado con `encodeURIComponent`, y el número va en formato internacional. Con contacto de marcador se comprueba la forma del enlace, no el destino.
- El mapa carga diferido (`loading="lazy"`) o detrás de una fachada que lo carga al tocar, sin errores de terceros en la consola.
- El día de hoy se resalta bien para la zona horaria del negocio.
- Sin scroll horizontal de 320 a 1440 px.
- El botón flotante no tapa contenido y se oculta al llegar a la franja de contacto o al pie.
- Portada móvil a 375 px con `100svh`: la barra del navegador no corta la acción principal ni la franja de datos vivos.
- La imagen de la portada es el elemento más grande del primer pintado (LCP) y no espera a JavaScript. Fuentes con `font-display: swap`, sin salto de layout (CLS).
- Cada imagen está dentro del peso de `imagenes.md`.
- Contraste AA, foco visible, un solo `h1`, nombres accesibles.
- Con movimiento reducido, la página se ve completa.
- Sin errores en la consola.
- Los comandos de validación que declara el repo.
- Están instalados los paquetes de `dependencias.md` que aplican. Cada uno tiene al menos un uso; el que no lo tiene se desinstala antes del cierre. No hay ninguno de la lista de prohibidas ni fuera de la lista sin aprobación.
- Cada dato tiene su fuente en la ficha o lleva el marcador de muestra. Ninguna calificación, precio, garantía o certificación es de muestra. Un contacto que falta usa el marcador evidente, no un dato con apariencia real. Sin lorem ipsum.
- La búsqueda del marcador de muestra coincide con la lista de `PENDIENTES.md`.
- El JSON-LD `LocalBusiness`, o el subtipo del giro, sale del mismo archivo de datos. No se emite mientras exista un marcador de muestra, igual que no se quita `noindex`.

## Reporte

- Qué se verificó, con la ruta de cada captura.
- Piso visual, punto por punto. Una excepción pedida por el usuario se marca así, no como fallo.
- Cada paquete instalado, para qué se usa y su peso. Cuál se desinstaló por no tener uso, y por qué alguno no se instaló.
- Qué no se hizo o quedó a medias, y por qué.
- Contenido de `PENDIENTES.md`.

No se reporta terminado si se saltó un paso.
