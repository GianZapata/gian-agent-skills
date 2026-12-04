# Reglas R1–R15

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
