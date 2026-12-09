# Piso visual

Mínimos que toda landing cumple. Se comprueban en capturas a 375, 768, 1024 y 1440 px, y en el ancho en que el usuario la está viendo. Un punto que falla se corrige antes de mostrar, salvo que sea una excepción pedida por el usuario: esa se conserva y se marca como tal.

El piso no elige paleta ni forma de las tarjetas. Eso lo decide la skill principal de marketing del host. Si el host no tiene una, la sección Tipografía y superficies es el mínimo.

## Imagen

1. La portada es una imagen o un campo de color que cubre el primer viewport completo. Nunca una miniatura en una columna. En móvil su alto se define con `100svh`, nunca con `100vh`.
2. Los servicios van en uno de los dos patrones de `secciones.md`. Con tarjetas, cada servicio tiene su propia imagen y dos no comparten foto. En lista editorial, la sección lleva una sola fotografía fuerte del oficio.
3. Ninguna pantalla completa de scroll queda sin imagen, gráfico o elemento visual propio. El mapa cuenta. Un fondo plano no cuenta. En móvil no hay más de dos pantallas seguidas de solo texto.
4. Todas las imágenes comparten luz, paleta y tratamiento de color.

## Fondo y color

5. La página usa al menos dos fondos de sección, uno claro y uno oscuro. Nunca un solo color de arriba a abajo.
6. No hay tres secciones seguidas con el mismo fondo.
7. Si la portada es oscura, la sección que la sigue es clara.
8. El acento va en la acción principal de cada pantalla. Fuera de ella, en dos elementos más como máximo por pantalla.

## Tipografía y superficies

Mínimo propio cuando el host no tiene una skill principal de marketing. Si la tiene, manda ella.

9. Titulares con `text-wrap: balance`. Párrafos con `text-wrap: pretty`.
10. `font-variant-numeric: tabular-nums` en horarios, teléfonos, calificaciones y contadores.
11. Párrafos de `55ch` a `65ch` de ancho.
12. Bordes finos de 1 px antes que sombras pesadas.
13. El claro es un tono cálido de papel y el oscuro un carbón profundo. Nunca blanco `#FFFFFF` ni negro `#000000` puros.

## Composición

14. Dos secciones seguidas no repiten esqueleto (por ejemplo, título a la izquierda y lista a la derecha). Se comprueba también en móvil, donde varias secciones tienden a quedar como título, frase y lista vertical.
15. Ninguna fila deja vacío más de un tercio de su ancho, en ningún ancho comprobado. Una rejilla que al cambiar de breakpoint deja una celda sola en su fila se reacomoda.
16. Una sección de datos (horario, contacto) no ocupa una pantalla completa por sí sola. Se combina con otra.
17. El texto sobre foto lleva degradado o velo, con contraste AA.
18. El título de la portada no tapa al sujeto de la foto.

## Movimiento

Los efectos y sus límites están en `efectos.md`.

19. El `h1` y la imagen de la portada se ven desde el primer pintado.
20. Están todos los efectos de base.
21. Los opcionales de movimiento son cinco como máximo, con un solo protagonista.
22. Una entrada animada se aplica al grupo, nunca a cada bloque.
23. Todo elemento clicable responde al cursor, al foco y al toque.
24. El carrusel tiene flechas, deslizamiento y teclado. No avanza solo.
25. Con `prefers-reduced-motion`, todo el contenido se ve y nada se anima.
26. No aparece nada de la lista «Lo que delata a una página hecha por IA».

## Acción

27. En cada pantalla de scroll hay una acción de contacto visible o a un toque.
28. En cinco segundos se entiende qué es el negocio, dónde está y cómo contactarlo.
29. La prueba va junto a la acción: la calificación con su fuente, o una opinión, se ve en el primer viewport al lado de la acción principal.
30. Si hay opiniones, la sección empieza antes de la mitad de la página.

## Contenido

31. Cada servicio dice qué problema resuelve con palabras del cliente: el síntoma («rechina al frenar»), no solo el nombre técnico.
32. Un mismo dato de contacto u horario se muestra completo dos veces como máximo en toda la página. Los botones de acción no cuentan.
33. Filas con el mismo valor se agrupan. Un horario con días iguales se escribe por rangos.
34. La página lleva al menos tres secciones de contenido de `secciones.md`, además de la estructura base. Cada una contesta una duda del cliente.
