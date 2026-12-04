# Auditar un flujo completo

Un flujo (wizard, alta en varios pasos, importación) se audita entero. Los hallazgos salen de comparar pasos, no de mirar cada uno aislado.

## Recorrido

- Avanza hasta el paso anterior al que confirma. Nunca confirmes.
- Captura cada paso en su estado inicial y con datos.
- Si avanzar exige escribir, aplica la escritura declarada de `SKILL.md`. Sin declaración, audita hasta donde llegues y reporta el resto como no verificado.
- Anota todo lo que quedó creado (borradores, archivos subidos) en «Quedó creado» del reporte.

## Tabla del flujo

Llénala antes de aplicar las reglas. Va al inicio del reporte del flujo.

| Paso | Qué decide el usuario | Qué información ve | Qué repite de otro paso o panel | Espacio vacío | Efecto del botón |
|---|---|---|---|---|---|

## De la tabla a los hallazgos

| Lo que muestra la tabla | Regla |
|---|---|
| «Decide» vacío | R8: el paso se funde con el vecino |
| El mismo dato en encabezado, panel lateral y pie | R3 |
| Panel lateral lleno de guiones o ceros en el primer paso | R11 |
| Último paso con efecto externo y sin el contenido que sale | R14 |
| Un valor elegido que no coincide con el resumen o la proyección | R15 |
| Más de un tercio del alto del paso vacío a 1440 | R4 o R5 |

## Conteo

Reporta tres números y cuántos sobran según la tabla: pasos, clics y campos hasta terminar.

## Reutilización

Si el flujo contiene una acción que otra pantalla también ofrece (mismo `verbo + objeto` en `inventory.md`), compara las dos capturas y aplica R13.
