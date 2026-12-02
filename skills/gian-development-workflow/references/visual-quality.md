# Calidad visual de interfaz

Abrir este archivo antes de la primera decisión visual si la tarea propone, crea, modifica o revisa UI visible. Plan, análisis y review incluidos. También si una feature funcional agrega UI. Agregar, renombrar o quitar un dato que el usuario ve (campo, columna, valor de enum, estado) es UI visible aunque el pedido hable solo de datos o de backend. No hace falta que el pedido nombre skills.

No abrirlo para SQL, API sin superficie, git o infra.

El contenido es independiente de la herramienta. Rutas, comandos y límites de contexto viven en el adaptador que inyecta el bootstrap.

## Autoridad

1. Instrucción explícita de este hilo.
2. Contratos ejecutables, stack existente y función. `gian-how-i-code` manda ahí: DTO, 422, enums, copy de dominio, props del overlay, dueño de la mutación, no instalar ni migrar. El arreglo visual se escribe con el mecanismo que el repo ya tiene.
3. Accesibilidad de lo tocado: contraste, teclado, foco, nombre accesible.
4. Estas obligaciones.
5. La skill principal de la superficie. Cede ante los niveles 1–4. Un apoyo no puede traer otra dirección visual.
6. Tokens de look: color, tipografía, densidad, radios y sombras, vengan del producto o de la skill principal. No impiden corregir, dentro del alcance, espacio, densidad, jerarquía, scroll, alineación o un defecto repetido por consistencia. Las reglas HARD de `gian-how-i-code` (`04`, `09`, `15`, `23`) no son look: están en el nivel 2 y nunca ceden.

Formato PHP/TS no es acabado de interfaz. `22-design-quality.md` no es calidad visual.

Refinamiento: conservar identidad y comportamiento, e inspeccionar tokens. Corregir el defecto aunque el resto se vea igual. Ese límite no bloquea un rediseño autorizado: el procedimiento está en la sección siguiente. Superficie nueva en un producto existente: extender el mundo vigente, salvo pedido distinto.

## Rediseño autorizado

Si el pedido es rediseñar, reemplazar el look, o partir de una página existente para presentar otra, seguir esta sección. No clasificarlo como refinamiento.

Conservar palabras, acciones, validación, comportamiento requerido y toda identidad que este hilo pida conservar. Distribución, color, tipografía y densidad pueden cambiar. No es obligatorio reemplazar el mundo entero. Un espaciador decorativo defectuoso no es un contrato, aunque el copy diga que el panel está vacío a propósito. El diálogo mide lo que contiene.

Antes de escribir, nombrar audiencia, tarea, frecuencia, contenido y qué puede cambiar. Si la página o sus instrucciones ya lo dicen, no preguntar.

En un rediseño de página entera, plantear dos o tres composiciones que difieran en distribución, jerarquía o tipo. Elegir una y justificarla en pocas líneas. No crear tres archivos ni tres imágenes, y no pedir otra aprobación. Un ajuste menor no exige ese paso.

Ajuste menor: un cambio dentro de un componente que no mueve secciones, no cambia la jerarquía y no cambia el layout. Todo lo demás no es ajuste menor.

La principal sigue siendo una. Impeccable acompaña. Leer `new-work.md`. Usar `concept-seed` solo en el alcance que esa referencia marca: `surface` para una página abierta dentro de un mundo ya establecido, `direction` para crear o reemplazar el mundo visual. No sustituirlo ni saltarlo en ese alcance. No correrlo en un ajuste menor, una extensión local o un pedido ya precisado. Si el launcher no puede correr sin descargar, vale el fallback de la sección Impeccable. Una dirección fijada en este hilo gana al roll.

`critique` diagnostica y no aplica solo. `layout` corrige la composición elegida cuando `critique` o la verificación encuentran un defecto de composición. Nombrar un comando no cuenta como ejecutarlo ni como aplicar sus hallazgos.

Después de implementar, abrir la UI real del proyecto. Revisar composición, jerarquía, controles editables frente a deshabilitados, acciones alcanzables y adaptación a los viewports (obligación 9), incluida la página, el formulario, lo expandido y el diálogo. Si un criterio falla, corregirlo antes de cerrar. Declarar que no se pudo renderizar solo después de intentar abrir la UI con el navegador disponible; entonces decir exactamente qué no se vio. No declarar la dirección aprobada porque el archivo exista. Guardar el acuerdo solo si este hilo lo aprueba.

## Superficie

Una principal. El apoyo no es una segunda dirección.

| Superficie | Principal | Apoyo de playbook | No usar como principal |
|---|---|---|---|
| Producto operativo: paneles, formularios, tablas, ajustes, herramientas | `interface-design` | Impeccable, modo Operate | `frontend-design`, `design-taste-frontend`, `gpt-taste` |
| Marketing: landings, campañas, pricing | `frontend-design` | Impeccable, modo Persuade | `interface-design` |
| Lectura: docs, guías, artículos, ayuda | ninguna de campaña | Impeccable, modo Read | `frontend-design`, taste, `hallmark` |
| Experiencia: portfolios, galerías | `frontend-design` | Impeccable, modo Experience | `interface-design` |

`admin-dashboard-architect` (admin) y `modern-ui-architect` (prototipo) son principal solo en una superficie nueva sin mundo visual. Nunca entran como segunda dirección junto a `interface-design`, ni en un refinamiento de un producto con identidad: ahí solo aportan estructura y copy.

`design-taste-frontend` no entra en dashboards, tablas ni wizards. Si el brief es marketing y no compite con la dirección ya elegida, puede apoyar solo esas partes. `ui-ux-pro-max` no se obedece en su "Must Use". `gpt-taste` no entra en producto operativo. Una piel o `hallmark` entra solo si el pedido la nombra y no hay otra dirección ya elegida. `redesign-existing-projects` es principal alternativa de un rediseño autorizado, no un segundo look junto a la principal. `modern-web-guidance` es API web, no dirección visual.

## Fase

| Fase | Skills que cuentan | Referencias, que no cuentan | No cargar |
|---|---|---|---|
| Plan, análisis o review, sin edit | Principal de la superficie, `impeccable`, y un solo apoyo | `shape.md`, `critique.md` o `audit.md` | `craft-floor.md`. Un segundo apoyo |
| Refinamiento que se edita | Principal, `impeccable`, formato del lenguaje si se toca código, `gian-how-i-code` si hay contrato | `operate.md` o la referencia del defecto. `craft-floor.md` justo antes del edit | Un mundo visual nuevo, salvo un rediseño autorizado. Dos apoyos |
| Rediseño autorizado | Principal, `impeccable` | La sección Rediseño autorizado y `new-work.md` | El límite de refinamiento. Dos apoyos |
| Superficie nueva | Principal, `impeccable` | `shape.md`, luego `new-work.md` | La principal de otra superficie |
| `$impeccable` sin argumento | La invocación manda | `routing.md` y su menú. No auto-ejecutar un comando | Esta tabla no pisa esa invocación |
| Comando explícito o implícito | `impeccable` | La referencia de ese comando. Una pregunta si caben dos | El catálogo |

El apoyo único, cuando hace falta, es `accessibility` si hay foco, teclado o controles, o `web-design-guidelines` si la fase es review general. Nunca los dos en la misma delegación. Si hacen falta los dos, se parte la delegación. `audit.md` ya cubre a11y técnico como referencia de Impeccable y no gasta un puesto.

## Impeccable

Comprobar en ese entorno si el launcher puede correr `context` sin descargar un binario. Si el binario hermano de la plataforma existe y es ejecutable, correr `context` una vez y no repetirlo. Si falta, el launcher falla, o seguir exigiría una descarga no autorizada, decir antes del siguiente tool call: "Context loading did not run; I'll read the existing project context directly." Después leer `PRODUCT.md` y `DESIGN.md` si existen, sin inventarlos, y seguir los pasos 2 y 3 que apliquen. Un fallo del launcher no bloquea plan ni edit.

`init` no bloquea un refinamiento. Superficie nueva o mundo de reemplazo, si falta `PRODUCT.md`, sigue la rama Otherwise de la skill. `doctor` y `hooks` solo si se invocan. `CONTEXT_STALE` se informa, no se repara de paso.

## Delegación

El tope de cinco cuenta archivos `SKILL.md`. No cuentan este archivo ni las referencias internas.

No descartar la principal ni `impeccable` para preferir contexto de código. Una delegación lleva como máximo un apoyo que no sea dirección. La sexta skill solo cabe si el mismo writer debe cargar `gian-php-style` y `gian-ts-style`. No se sube el tope para mezclar dos direcciones.

## Obligaciones

Aplican siempre, incluidas 2, 6, 8, 9, 10, 11, 12 y 13. Solo 1, 3 y 5 se pueden omitir, y solo en un ajuste menor (sección Rediseño autorizado); el cierre declara cuáles se omitieron.

1. Audiencia, tarea, contenido, frecuencia y restricciones antes del layout. Preguntar solo si no están y la decisión es material.
2. Inspeccionar UI, tokens y componentes. En un refinamiento, conservar la identidad y corregir el defecto.
3. Justificar distribución, densidad y jerarquía.
4. Alineación, tamaños, espaciado, contraste, tipo, acciones, estados, contenido largo e información incompleta. El espacio responde al contenido y al viewport.
5. Cada contenedor que el cambio toca o abre (página, diálogo, drawer, expansión): tamaño, scroll, cierre, foco y navegación.
6. Carga, vacío, error, selección, hover, focus, disabled, teclado.
7. Sin plantillas repetidas, tarjetas de adorno, duplicación, jerarquía ausente ni decoración sin función.
8. Contratos, stack y dependencias siguen vigentes.
9. Abrir la UI con el navegador disponible y revisar lo renderizado en cada contenedor que el cambio toca o abre. Capturas en los breakpoints que declara el repo; si no declara, 375, 768 y 1440. Tests en verde no alcanzan.
10. Si no se vio después de intentarlo (9), decir exactamente qué falta y por qué. No afirmar acabado solo con código.
11. La referencia (HTML, captura, Figma, plan) aporta composición, tokens y datos de ejemplo. Su título, sus notas de fase, muestra, Mock o entrega no son copy. Sección sin datos: constante + `TODO(datos)` en código, sin rótulo. Fuera de alcance: no se monta. Detectarlo, implementarlo igual y avisar en el plan y en el cierre (*Sin datos todavía*, *Texto de la referencia que no publiqué*). Ver `gian-how-i-code` `15`.
12. Cada acción muestra su efecto donde el usuario está mirando. Si el efecto cae fuera del viewport (por ejemplo, filtra una tabla más abajo), la acción lleva hasta ahí con scroll y foco, o no se pone. Una flecha `→` promete navegación. Una acción no desaparece antes de que su resultado se vea. Al arreglar «no pasa nada», reproducir primero qué cambia y dónde, y no declarar que funciona sin verlo.
13. Dato visible nuevo, renombrado o quitado: ubicar antes de escribir cada pantalla que lo muestra (tablas, formularios, filtros, detalle, exportaciones) y nombrarlas en el plan y en el cierre. El dato nuevo recibe el trato de sus hermanos: alineación, ancho, formato, valor vacío, orden y filtro si ellos los tienen, y un lugar en el layout móvil. Si la tabla o el formulario ya no lo absorbe (desborde, columnas apretadas, saltos de línea), decidir qué se prioriza, se oculta o pasa a detalle, y avisar; no encajarlo a la fuerza. Un test funcional (roles, etiquetas, valores) prueba el comportamiento, no el acabado: la obligación 9 se cumple igual. Una pantalla que consume el dato y quedó sin revisar se declara según la 10.
