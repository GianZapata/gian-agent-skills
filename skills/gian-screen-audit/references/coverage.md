# Cobertura fuera de R1–R15, D1–D7 y V1–V5

Cuatro revisiones que se hacen en cada pantalla auditada. En el reporte llevan su letra en lugar del número de regla.

## E. Estados

Provócalos con interceptación de red o con datos que ya existan. No escribas para verlos.

| Estado | Cómo provocarlo | Falla si |
|---|---|---|
| Vacío | Responder la lista vacía; buscar algo que no existe | No dice qué hacer, o deja tarjetas y encabezados sin contenido |
| Cargando | Retrasar la respuesta | No hay indicador, o la pantalla salta al llegar los datos |
| Error | Responder 500 | Pantalla en blanco, error crudo, o no hay forma de reintentar |
| Sin permisos | Responder 403, o entrar con un rol menor | Muestra acciones que luego fallan |
| Datos largos | Nombre de 80 caracteres, monto de 10 cifras, 50 filas | Texto cortado sin tooltip, columnas que se montan, overflow |

Si el cliente de la app rechaza la respuesta simulada, copia una respuesta real del mismo endpoint y cambia solo el código y el cuerpo del error. Si aun así no se ve el estado, va a «No verificado» con lo que se intentó.

Lo que no se pudo provocar va a «No verificado» con el motivo.

## C. Consistencia entre pantallas

Solo se compara contra pantallas ya auditadas. Se revisa al cerrar cada módulo.

- El mismo concepto con nombres distintos.
- La misma acción en posiciones distintas (guardar a la izquierda en una, a la derecha en otra).
- Tablas o formularios hermanos con patrones distintos.
- Formatos de fecha, moneda o teléfono que cambian entre pantallas.

Un hallazgo C nombra las dos pantallas y cuál de las dos formas se propone como norma.

## Bug. Consola y red

- Errores de JavaScript en consola.
- Respuestas 4xx o 5xx al cargar.
- La misma petición repetida al cargar.
- Un recurso que no carga (imagen, fuente, icono).

Se copia el mensaje exacto y la URL de la petición, sin tokens ni cookies.

## A. Accesibilidad básica

- Foco visible en cada control al recorrer con tab.
- Orden de tab que sigue el orden visual.
- Control interactivo sin nombre accesible (botón de solo icono sin `aria-label`).
- Texto con contraste insuficiente contra su fondo.
- Modal que no atrapa el foco o no cierra con Escape.

Esto no es una auditoría WCAG. Si el usuario la pide completa, remite a la skill `accessibility`.
