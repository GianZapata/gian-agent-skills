# Datos de muestra

Sirven para que la propuesta se vea completa cuando un dato no está a la mano. Son provisionales: se reemplazan con el dato real antes de publicar.

## Qué puede ser de muestra

| Dato | Cómo se escribe |
|---|---|
| Servicios y su línea descriptiva | Los habituales del giro, sin marcas, descritos desde el síntoma del cliente |
| Horario | Uno razonable para el giro y la ciudad |
| Frase de portada y textos de sección | Específicos del giro y del lugar, sin superlativos |
| Reseñas | Texto corto y creíble. Autor genérico («Cliente del taller»), sin nombre de persona real, sin fecha y sin plataforma |
| Preguntas frecuentes | Las habituales del giro, con respuestas que no prometen plazos ni resultados |
| Pasos de cómo trabaja | Los habituales del giro, sin costos ni tiempos |
| Razones para elegirlo | Solo con datos que ya están en la ficha. La frase puede ser de muestra; el dato, no |
| Zona que atiende | Colonias reales cercanas a la dirección, marcadas como muestra hasta que el dueño las confirme |
| Cifras del negocio (años, clientes atendidos) | Redondas y modestas |
| Imágenes | Generadas o de banco, según `imagenes.md` |

## Contacto: marcadores evidentes

Un contacto que falta no se inventa con apariencia real. Lleva un marcador que nadie confunde con un dato y que no llega a nadie.

| Dato | Marcador |
|---|---|
| Teléfono y mensajería | Ceros con el formato del país: `(00) 0000 0000`. Nunca una secuencia como `1234567`, que puede existir |
| Correo | `contacto@example.com`. `example.com` está reservado para ejemplos. Un dominio inventado (`correo.com`, `empresa.com`) tiene dueño |
| Dirección | `Calle Ejemplo 123` con la ciudad real. El mapa se centra en la ciudad o no se monta |
| Enlaces de llamar, mensaje y correo | Se construyen con el marcador, para probar el recorrido |

## Texto

Sin lorem ipsum. El texto de muestra se escribe en el idioma de la página y para el giro: cambia la longitud real de cada bloque, y un prospecto lee el latín como página sin terminar.

## Qué nunca es de muestra

Si falta, el elemento se quita.

- Calificación y número de reseñas. Una reseña de muestra no se atribuye a una plataforma ni a una persona real.
- Precios, promociones, garantías y certificaciones. Son promesas que obligan al negocio.

## Cómo se marca

- En el archivo de datos, cada dato de muestra lleva un marcador que se puede buscar con una sola búsqueda (por ejemplo un campo `muestra: true` o un comentario `MUESTRA`).
- La página no lo rotula: no hay etiqueta «ejemplo», «demo» ni «muestra» a la vista.
- `PENDIENTES.md` lista cada dato de muestra, dónde aparece y qué hay que pedirle al dueño.
- En cada parada y en el cierre, el reporte los enumera.

## Antes de publicar

Mientras la búsqueda del marcador devuelva resultados, no se quita `noindex` ni se emite JSON-LD `LocalBusiness`. Un dato de muestra que el dueño no confirma se quita, no se publica.
