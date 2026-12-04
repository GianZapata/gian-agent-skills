# Changelog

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
