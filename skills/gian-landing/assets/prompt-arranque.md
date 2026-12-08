# Prompt de arranque

Pegar en el agente de construcción, con la ficha llena.

```text
Carga la skill gian-landing y síguela de principio a fin.

Vas a construir la landing de un negocio. Usa el stack que ya tiene el repo.

FICHA
{pegar assets/ficha.md llena}

ESTILO
{lo que el usuario describió, con sus palabras; o "no definido"}

REGLAS DE ESTA CORRIDA
- Primero dime qué entendiste del negocio, qué patrón de servicios usarás (tarjetas con foto o lista editorial) y qué imágenes hacen falta. Usa las que ya existen y genera las que falten. Si no puedes generar, dame el prompt ya lleno y PARA.
- Con las imágenes listas, construye solo la portada. Ábrela en el navegador, captúrala a 375, 768, 1024 y 1440, responde el autoexamen y PARA. Pregunta una sola cosa: si sigues con esa portada.
- No construyas otra sección antes de esa respuesta.
- Lo que en la ficha diga MUESTRA, complétalo con datos de muestra según la skill, márcalo en el archivo de datos y lístalo en PENDIENTES.md. Contacto que falte: marcador evidente (teléfono en ceros, correo en example.com). Calificación, precios, garantías y certificaciones nunca son de muestra: si faltan, quita el elemento. Sin lorem ipsum.
- Un commit por paso. No hagas push.

AL TERMINAR
Reporte con capturas, piso visual punto por punto y PENDIENTES.md.
```
