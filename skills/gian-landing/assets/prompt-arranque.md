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
- Primero dime qué entendiste del negocio y qué imágenes hacen falta. Usa las que ya existen y genera las que falten. Si no puedes generar, dame el prompt ya lleno y PARA.
- Con las imágenes listas, construye solo la portada. Ábrela en el navegador, captúrala a 375, 768, 1024 y 1440, responde el autoexamen y PARA. Pregunta una sola cosa: si sigues con esa portada.
- No construyas otra sección antes de esa respuesta.
- No inventes reseñas, cifras, precios ni personas. Lo que falte, quítalo y anótalo en PENDIENTES.md.
- Un commit por paso. No hagas push.

AL TERMINAR
Reporte con capturas, piso visual punto por punto y PENDIENTES.md.
```
