# Changelog

## 2.1.0

Agrega dos familias de reglas, decisiones de diseño y corrige las mediciones.

- Familia D1–D7, densidad y jerarquía, con su script en `checks.md`.
- Familia V1–V5, acabado visual: alineación, sistema declarado, patrón que promete otra cosa, elemento que no sirve, texto cortado en reposo.
- Sección «Decisiones de diseño» en el reporte: dos opciones y elección del usuario; re-auditar e implementar solo toman las elegidas.
- Prueba de visión, campo `Fuente` en el hallazgo y línea `Visión` en el reporte.
- Pasada visual con orden fijo, escrita antes de medir y hecha por un subagente por pantalla cuando el host lo permite.
- R4 mide el ancho cubierto por contenido y contenedores.
- D1 mide la mayor franja vacía de la tarjeta.
- D6 mide las columnas por nodos de texto; `tintedHead` marca la cabecera con fondo propio para confirmar en la captura.
- Marcador cortado (`placeholderCut`) y formas por tipo de control (`shapes`).
- Script para medir elementos señalados.
- Inventario cruzado con las rutas del proyecto; sección «Sin enlace».
- La propuesta es una sola decisión, nunca condicional.
- R3 y R6 ampliadas.
- Severidad de paleta, de A y de V.
- Cobertura por pantalla y línea `Incompletas`; candidatos medidos con destino obligatorio; nombre de la regla en el encabezado del hallazgo; credenciales fuera de snapshots y resultados.
- Cobertura contrastada con los archivos de la pasada visual y de candidatos, y línea `Evidencia`; viewports declarados sin medir cuentan como incompletos; la medición ignora controles ocultos y lee alto y radio del marco del campo; `textInset` para el texto pegado al borde o al divisor; medición fija de cabecera y pie en zonas espejo.

## 2.0.0

Cambia el formato del reporte y el alcance por defecto.

- Tres modos: `inventario`, `auditar` y `re-auditar`. El alcance por defecto pasa de pantallas nombradas a toda la app, un módulo por corrida.
- El reporte deja de ser una tabla en el chat. Son archivos en `.audits/<fecha>/`, con un bloque por hallazgo que otro modelo puede implementar: criterio de aceptación, «No tocar» y veredicto del usuario.
- Carpeta de salida única. Capturas, scripts y temporales van dentro de `.audits/<fecha>/`.
- El modelo analiza sus propias capturas; el DOM y las mediciones solo confirman.
- Nuevo `references/checks.md`: script de medición (ancho útil, paddings, etiquetas y helpers, datos internos, textos repetidos, controles sin nombre).
- Reglas nuevas: R9 dato interno expuesto, R10 campo verificado contra el servidor, R11 anatomía del control, R12 control que una librería resuelve, R13 misma tarea con interfaces distintas, R14 confirmación a ciegas, R15 un paso contradice a otro.
- R2 cubre el envío sin confirmación. R3 cubre la repetición dentro de un campo. R6 tiene criterio. R8 cubre pasos sin decisión.
- Nuevo `references/flows.md`: auditoría de un flujo completo con tabla por paso y escritura declarada.
- Nuevo `references/coverage.md`: estados, consistencia entre pantallas, consola y red, accesibilidad básica.
- Nuevo `references/prompts.md`: prompts de relevo para auditar, implementar y re-auditar.
- Un hallazgo por causa, con lista de pantallas y componente de origen.
- Seguridad: se permite simular respuestas con interceptación de red.

## 1.0.0

- Auditoría en vivo de pantallas nombradas, en solo lectura.
- Reglas R1–R8 de densidad y fricción.
- Reporte en tabla con Top 5, No verificado y Valores restaurados.
