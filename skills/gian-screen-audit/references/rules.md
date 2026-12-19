# Reglas R1–R15, D1–D7 y V1–V5

Cada regla trae su criterio y un ejemplo. El criterio decide; el ejemplo solo ilustra. Los números se miden con `checks.md`, no se estiman.

## R1. Menú con 3 opciones o menos

Un menú se justifica con 4 opciones o más. Con 3 o menos, cada opción es una acción directa.

- Si no cabe el texto, icono con tooltip y `aria-label`.
- La acción destructiva conserva su variante de peligro y su confirmación.
- BAD: «Desvincular» junto a «Más acciones ▾», que solo contiene «Eliminar».
- GOOD: «Desvincular» y «Eliminar» visibles, la segunda en variante de peligro.

## R2. Modal que debería ser un bloque fijo

Un modal con 1 a 4 campos simples va como bloque fijo en la página. Los valores de ejemplo se muestran como texto, no como campos, salvo que editarlos sea la tarea.

- El modal se queda para lo destructivo o irreversible, y para flujos largos.
- Si el bloque fijo dispara algo que sale del sistema (mensaje, llamada, correo), el botón nombra efecto y destino y queda deshabilitado hasta que el destino sea válido. Eso reemplaza la confirmación del modal.
- BAD: botón «Probar» que abre un modal con un teléfono y cuatro campos de ejemplo.
- GOOD: campo de teléfono en la página y botón «Enviar prueba a +52 81…», deshabilitado sin número válido.

## R3. Dato repetido

Un valor se muestra una vez por bloque. Un estado se muestra en un solo lugar.

- Entre bloques: subtítulo que repite el correo del campo de abajo; chip de estado más una fila «Estado» con el mismo texto; vista previa de algo que la página ya muestra.
- Dentro de un campo: el valor completo en el sufijo del input, en una línea debajo y en la vista previa; «disponible» como icono, texto y chip.
- En un flujo: el mismo total en el encabezado, en el panel lateral y en el pie.
- El mismo conteo en una cifra, en el título de la tabla y en su pie.
- La misma salida ofrecida tres veces: migas, enlace de regreso y botón «Volver».
- El mismo horario o valor en el control, en una línea de ayuda y en un resumen.
- No es repetición si el segundo lugar agrega algo (motivo, fecha, desglose).

## R4. Contenedor angosto o acciones desalineadas

- Más del 30% del ancho útil vacío en escritorio, medido.
- «Volver» y las acciones de página comparten el borde del contenido, no el de la ventana.
- BAD: formulario al 40% del ancho con «Volver» pegado al borde derecho de la ventana.
- GOOD: dos columnas desde escritorio, o el bloque centrado con sus acciones en su mismo eje.

## R5. Tarjeta para poco contenido

Una tarjeta con una línea o un dato pasa a texto en el bloque vecino.

- BAD: tarjeta «Última prueba» con una sola línea.
- GOOD: línea en tono secundario bajo los botones.

## R6. Texto de ayuda que no agrega nada

Un helper se queda solo si da algo que la etiqueta y el placeholder no dan: formato, límite, consecuencia, o cómo dejar el campo sin cambios. Aplica igual al subtítulo de sección que enumera los campos de abajo.

- BAD: «Nombre» + «Nombre visible en el listado». «Datos del usuario» + «Actualiza nombre, correo, contraseña o rol».
- GOOD: «Déjala vacía para mantener la contraseña actual».
- Aplica igual al rótulo sobre el título que repite la sección o las migas y al subtítulo de una cifra que repite su etiqueta. BAD: «PLATAFORMA» sobre «Empresas»; «Total empresas» + «Registradas en plataforma».
- El texto nuevo se propone; no se cambia sin aprobación.

## R7. Campos que se pueden unir

- BAD: «Desde» y «Hasta» como dos selectores de fecha. Stepper ancho para un número pequeño.
- GOOD: un selector de rango. Un campo numérico corto.

## R8. Clics o pasos de más

- Cuenta los clics de la tarea principal de la pantalla y di cuántos sobran.
- En un flujo, un paso se queda solo si el usuario decide algo en él. Un paso sin decisión se funde con el vecino.
- BAD: paso «Subir» cuyo único contenido es elegir un archivo, seguido de «Revisar».
- GOOD: subir y revisar en la misma pantalla; la revisión aparece al cargar el archivo.

## R9. Dato interno expuesto

UUID, id de base de datos, clave de enum, token, timestamp crudo o ruta técnica a la vista del usuario final.

- Se quitan. Si soporte los necesita, van en un detalle plegado «Identificador» con botón de copiar.
- Si el dato es un secreto, la severidad sube (ver `severity.md`).

## R10. Campo verificado contra el servidor

Subdominio, slug, nombre de usuario, correo único, código. Debe tener todo esto:

- verificación con debounce al escribir, no al enviar;
- cuatro estados visibles en un solo lugar: verificando, disponible, ocupado, formato inválido (con el motivo);
- el resultado completo una sola vez, como link real (`href`) si es una URL;
- guardar deshabilitado mientras verifica o si está ocupado;
- si el cambio rompe accesos existentes, la advertencia va junto al campo.

Se prueba escribiendo un valor libre, uno ocupado y uno mal formado. Nunca se guarda.

## R11. Anatomía del control

- Texto o adorno a menos de 8px del borde o del divisor.
- Etiqueta y control tocándose o a menos de 8px.
- Campos hermanos con alturas o radios distintos.
- Placeholder con el mismo contraste que un valor.
- Vista de solo lectura hecha con inputs deshabilitados. Va como texto en filas.
- Panel lleno de guiones o ceros antes de tener datos. Aparece cuando hay algo que mostrar.
- Columna lateral que deja más de media pantalla vacía bajo su contenido.

## R12. Control hecho a mano que una librería resuelve

Moneda, teléfono, fecha, máscara, OTP, selector con búsqueda, carga de archivos, editor de texto, tabla con orden y paginación.

Señales: un campo de texto libre para un monto, sin separadores ni símbolo; un teléfono sin formato ni país; lógica de formato repetida en varios formularios.

La propuesta sigue este orden y se detiene en el primero que sirve:

1. Componente del sistema de diseño del proyecto.
2. Librería que ya está en el manifiesto.
3. Librería nueva: se verifica su API actual en la documentación (Context7 o equivalente) y se propone envuelta en un componente propio, para adaptarla una vez.

No se instala nada. El reporte las junta en «Librerías recomendadas» con: qué resuelve, qué pantallas la usarían, y si ya está instalada.

## R13. Misma tarea, interfaces distintas

Dos o más pantallas o modales hacen el mismo verbo sobre el mismo objeto con campos, vista previa o confirmación diferentes.

- Detección: en `inventory.md`, dos entradas con el mismo `verbo + objeto`. Se abren las capturas juntas y se comparan.
- Propuesta: un solo componente con variantes por contexto. Se nombra qué cambia entre usos: destino fijo o editable, datos reales o de ejemplo, canal.
- BAD: «Enviar mensaje» desde una fila muestra un textarea editable; «Probar mensaje» en ajustes muestra cuatro campos y una vista previa distinta.
- GOOD: el mismo bloque de vista previa y el mismo botón en los dos lugares; cambia solo de dónde sale el destinatario.

## R14. Confirmación a ciegas

Antes de un botón que dispara algo fuera del sistema, la pantalla muestra qué sale (el contenido real), a quién, cuándo y cuántos.

- BAD: «Se enviará 1 mensaje hoy» sin mostrar el mensaje.
- GOOD: el texto del primer mensaje con datos de un destinatario real del lote, y el conteo por fecha.

## R15. Un paso contradice a otro

Un valor elegido no coincide con lo que la pantalla siguiente dice. Se reporta como Bug.

- Un canal apagado en un paso que aparece programado en el resumen.
- Fechas o totales que no cuadran entre pasos.
- Singular y plural mal: «1 llamadas».
- La misma fecha en dos filas sin agrupar.

# Densidad y jerarquía (D1–D7)

R1–R15 miran el desperdicio funcional: clics, modales, datos repetidos. La familia D mira cuánto ocupa cada cosa y en qué orden aparece. Los umbrales se miden con `checks.md` sobre la captura de viewport y no dependen de ninguna librería.

Fuentes del criterio: guías de densidad de dashboards, de visualización de datos y de interfaces web. Este archivo ya trae los umbrales; no hace falta cargar otras skills.

La paleta no es hallazgo por gusto. Solo entra si el texto falla el contraste WCAG (4.5:1 normal, 3:1 grande) o si dos series de un gráfico no se distinguen. Un cambio de dirección visual va a «Decisiones de diseño», nunca como hallazgo. Un color que contradice el tema declarado es V2.

## D1. Tarjeta o panel con mucho vacío

Una franja vacía continua mide más del 40% del alto de la tarjeta (`density[].emptyRatio` mayor a 0.40).

- No cuenta el vacío de un estado vacío bien diseñado, que tiene su propio mensaje y acción.
- Propuesta: alto según el contenido, o juntar la tarjeta con su vecina en la misma fila.
- BAD: una tarjeta de pagos próximos con dos filas y 300px de alto porque copia el alto de la tarjeta de al lado.
- GOOD: la tarjeta mide lo que sus dos filas necesitan y la columna sobrante muestra otra tarjeta.

## D2. Control ligado a otro en una fila aparte

Dos controles que deciden lo mismo están en filas distintas (`tied[]` con `sameRow: false`).

- Ligados: el rango de fechas y el selector de periodo, la búsqueda y sus filtros, la paginación y el tamaño de página.
- Propuesta: el control dependiente aparece en la misma fila, junto al que lo activa.
- BAD: «Hoy · 7 días · 30 días · Personalizado» arriba y el campo de rango en una fila propia debajo.
- GOOD: al elegir «Personalizado», el campo de rango aparece a su derecha en la misma fila.

## D3. Aviso más alto que su contenido

Un aviso, banner o alerta de una línea mide más de 1.8 veces el alto de esa línea más su padding (`notices[].ratio` mayor a 1.8), o ocupa una banda de ancho completo con un título, un párrafo y una acción que caben en una línea.

- Propuesta: una fila con icono, texto y acción a la derecha.
- Con varios ítems, título arriba y lista debajo. Ahí el alto sí está justificado.
- BAD: una banda de 120px para «20 registros por revisar · Revisar».
- GOOD: una fila de 48px con el mismo texto y la acción al final.

## D4. KPIs fuera del orden de prioridad

Las cifras de arriba no siguen la prioridad de quien usa la pantalla.

- Si el proyecto declara la prioridad (documento de diseño, manifiesto, AGENTS), manda esa.
- Si no la declara: primero lo que pide una acción, luego dinero, luego tasas y porcentajes, al final conteos de contexto.
- Lo que pide una acción va arriba a la izquierda o como primera cifra de la franja.
- No es hallazgo si el orden ya sigue la regla. No inventes una prioridad que la pantalla no permite deducir: si dudas, anótalo como pregunta en «No verificado».

## D5. Tabla que debería ser lista o cifras en línea

Una tabla con menos de 3 filas o menos de 3 columnas reales, o con una cabecera que es adorno (`tables[]` con `rows < 3` o `colCount < 3`, o cabecera con radio, fondo fuerte o sombra propia).

- Propuesta: lista de pares etiqueta–valor, cifras en línea o una franja de celdas.
- Si la tabla crece con los datos (listado paginado), no aplica con pocas filas de prueba.
- BAD: un resumen por canal como tabla de dos filas con la cabecera en una pastilla redondeada.
- GOOD: dos filas tipo lista, cada canal con sus cifras en línea.

## D6. Columna mucho más ancha que su contenido

Dos casos:

- Una columna mide más del doble de su valor más largo mientras otra columna de la misma tabla se trunca o parte su texto (`tables[].cols[]` con `ratio` mayor a 2 y otra con `truncated`).
- Las columnas se reparten el ancho de la tarjeta sin necesitarlo: más de la mitad del ancho de la tabla es aire entre valores cortos (`tables[].spare` mayor a 0.50). Fechas, montos y estados quedan lejos de la columna que los nombra.
- Propuesta: ancho según el contenido para fechas, montos y estados; el texto libre se lleva el sobrante. Si no hay texto libre, la tabla no ocupa todo el ancho o el espacio pasa a D7.
- BAD: la columna Fecha ocupa 300px para «2 dic 11:05» y el nombre del destinatario sale cortado.
- GOOD: Fecha al ancho de su valor y el nombre completo.

## D7. Espacio libre que podría mostrar un dato existente

Una zona vacía grande (más del 25% del ancho útil en una fila, o una columna de la grilla sin uso) junto a contenido que tiene datos relacionados que la pantalla no muestra.

- La propuesta nombra de dónde sale el dato: el campo del modelo, el endpoint o la otra pantalla que ya lo enseña.
- Nunca inventes un dato, una métrica ni un gráfico que el sistema no tiene. Si no hay dato, la propuesta es achicar o reacomodar (D1, R4), no rellenar.
- BAD: «agregar un gráfico de tendencia» sin que exista la serie.
- GOOD: «mostrar la fecha del último pago, que ya está en la ficha del deudor».

# Acabado visual (V1–V5)

La familia V mira lo que solo se ve en la captura. Cada regla exige un criterio que otro pueda comprobar; una impresión que no se puede escribir así no es hallazgo. Antes de señalar una forma o un color se lee el tema, los tokens o el documento de diseño del proyecto: el sistema declarado manda.

## V1. Alineación rota

Elementos hermanos de un bloque, o de zonas espejo (dos mitades, dos columnas), que deberían compartir borde o renglón y difieren de 2 a 12 px. Se confirma con «Medir elementos señalados» (`checks.md`).

En una pantalla partida en zonas (dos mitades, columnas hermanas), mide siempre con «Medir elementos señalados» el primer y el último texto de cada zona. Una diferencia de 2 a 12 px en `top` o `bottom` entre zonas es candidato, aunque nadie la haya visto.

- Criterio de aceptación: diferencia de 0 a 1 px.
- BAD: una etiqueta que arranca 6 px a la derecha del borde del pie de su mismo panel; los pies de dos mitades a distinta altura.
- GOOD: un solo eje por bloque.
- No es V1: una diferencia mayor a 12 px, ni un bloque centrado frente a un logo o un pie anclados al margen de la página. Eso es composición; si estorba, va a «Decisiones de diseño».

## V2. Fuera del sistema declarado

Dos casos: dos botones, casillas, interruptores o chips del mismo tipo con forma distinta en la misma pantalla (`shapes[]` da el radio de botones, casillas e interruptores; el chip, el alto y el grosor se ven en la captura); o un control o color que contradice el valor que el tema declara. Los campos de formulario hermanos son R11.

- No es hallazgo: botones en cápsula con campos de radio chico cuando se repite igual en todas las pantallas; eso es decisión del sistema.
- Sin tema declarado, proponer unificar formas o cambiar el color de acento va a «Decisiones de diseño».

## V3. Patrón que promete otra cosa

- Texto estático donde la convención pone un enlace o una acción.
- Icono que no corresponde a la acción.
- Control que no parece control, o texto que parece enlace y no lo es.
- Un mismo lugar que cambia de significado entre vistas.

Antes de proponer el enlace que falta, comprueba en las rutas que la función existe; si no existe, la propuesta es quitar el texto.

- BAD: «Acceso corporativo» junto a «Recordarme», donde va la recuperación de contraseña; «Volver» con una X; un chip que en detalle dice el estado de la empresa y en edición la disponibilidad del subdominio.

## V4. Elemento que no le sirve a quien usa la pantalla

Se decide con la frase «quién y para qué» (`SKILL.md`, paso 2). Adorno sin relación con la tarea ni con el producto, bloque de venta en una pantalla interna, lenguaje de arquitectura a la vista.

- Un texto que repite algo de la pantalla es R6. V4 es para lo que no repite nada y aun así no le sirve a quien la usa.
- Propuesta: quitarlo. Si quitarlo deja un hueco que pide rediseñar, va a «Decisiones de diseño».
- Nunca se rellena con datos, métricas ni vistas previas que el sistema no tiene (D7).
- BAD: una flecha gris gigante en el panel de un login; «Aislamiento por empresa» en el pie.

## V5. Texto cortado en reposo

Un marcador, una etiqueta o un botón recortado a 1440 sin que el usuario haya escrito nada (`controls[].placeholderCut`, o visible en la captura).

- BAD: «Buscar por nombre o domin».
