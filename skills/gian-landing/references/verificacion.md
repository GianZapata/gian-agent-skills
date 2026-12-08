# Verificación

## Autoexamen

Se responde por escrito, mirando capturas, antes de mostrar la portada y antes del cierre. Cada respuesta que incumple el piso se corrige primero.

1. ¿Qué parte del primer viewport es imagen o color?
2. ¿Cuántos fondos de sección distintos hay? ¿Hay tres secciones seguidas iguales?
3. ¿Cuántas imágenes distintas hay y cuántos servicios?
4. ¿Alguna fila deja más de un tercio vacío en algún ancho? Decir cuál y en qué ancho.
5. ¿Qué dos secciones se parecen más? ¿Comparten esqueleto?
6. ¿Qué se mueve al cargar, al bajar y al pasar el cursor? ¿Falta algún efecto de base? ¿Cuáles opcionales se eligieron y cuál es el protagonista?
7. ¿Aparece algo de la lista de lo que delata a una página hecha por IA?
8. ¿Dónde está la prueba respecto a la acción principal? ¿En qué punto de la página empiezan las opiniones?
9. ¿Qué dato aparece completo más de dos veces? ¿Hay filas idénticas sin agrupar?
10. ¿Cada servicio dice qué problema resuelve con palabras del cliente?
11. ¿Qué es relleno o dato de muestra?
12. Si el usuario dijera "le falta algo", ¿qué sería? Corregirlo antes de mostrar.

## Capturas

Página completa a 375, 768, 1024 y 1440 px, y en el ancho en que el usuario la está viendo. Se guardan en el proyecto. Tests o build en verde no cuentan como haber visto la página.

## Comprobaciones

- Funcionan llamar, mensaje, correo y cómo llegar.
- El mapa carga.
- El día de hoy se resalta bien para la zona horaria del negocio.
- Sin scroll horizontal de 320 a 1440 px.
- El botón flotante no tapa contenido.
- Contraste AA, foco visible, un solo `h1`, nombres accesibles.
- Con movimiento reducido, la página se ve completa.
- Sin errores en la consola.
- Los comandos de validación que declara el repo.
- Cada dato tiene su fuente en la ficha o lleva el marcador de muestra. Ninguna calificación, precio, garantía o certificación es de muestra. Un contacto que falta usa el marcador evidente, no un dato con apariencia real. Sin lorem ipsum.
- La búsqueda del marcador de muestra coincide con la lista de `PENDIENTES.md`.

## Reporte

- Qué se verificó, con la ruta de cada captura.
- Piso visual, punto por punto.
- Qué no se hizo o quedó a medias, y por qué.
- Contenido de `PENDIENTES.md`.

No se reporta terminado si se saltó un paso.
