# Formato de los archivos

Todo vive en `.audits/<AAAA-MM-DD>/`. Las rutas dentro de los reportes son relativas a esa carpeta, para que el archivo se pueda pasar solo.

```
.audits/<AAAA-MM-DD>/
  inventory.md
  index.md
  <módulo>.md            uno por corrida de auditar
  reaudit.md
  shots/<módulo>/<pantalla>-<estado>-<viewport>.png
  scripts/               scripts propios, si hicieron falta
  tmp/<módulo>-visual.md   pasada visual, una sección por pantalla
  tmp/<módulo>-candidatos.md   candidatos medidos y su destino
```

Nombres de captura en minúsculas y con guiones: `users-create-default-1440.png`, `users-create-invalid-email-1440.png`. La re-auditoría agrega `-after`.

## `inventory.md`

```
# Inventario · <AAAA-MM-DD>

Roles: admin (http://…:puerto), operador (http://…:puerto)
Viewports: 1440

| Ruta | Rol | Módulo | Compartida | Acciones con efecto | Estado |
|---|---|---|---|---|---|
| /users | admin | Usuarios | no | eliminar usuario | pendiente |
| /users/create | admin | Usuarios | no | crear usuario | pendiente |

## Flujos
- Alta de envío: /sendings/create, 3 pasos. Exige subir un archivo.

## Orden propuesto
1. Usuarios — formularios compartidos con otros módulos.

## No accesible
- /reports: 403 con los dos roles.

## Sin enlace
- /sendings/14/review: abierta con un ID del listado de envíos; ninguna pantalla la enlaza.
```

`Estado`: `pendiente`, `auditada`, `no accesible`. `Acciones con efecto` se escribe como `verbo + objeto`; dos filas con la misma entrada son candidatas a R13.

## `<módulo>.md`

```
# <Módulo> · <AAAA-MM-DD>

Pantallas: /users, /users/create, /users/3/edit
Rol y viewport: admin · 1440
Visión: archivo — botón principal cobalto arriba a la derecha; zona vacía más grande a la derecha del formulario; ninguno
Incompletas: /users/3/edit
Evidencia: tmp/<módulo>-visual.md · <n> pantallas; tmp/<módulo>-candidatos.md · <n> candidatos
Resumen: 1 Alta · 3 Media · 4 Baja

## Cobertura
| Pantalla | Visual | Interacción | Estados | Consola y red | Medición | Candidatos |
|---|---|---|---|---|---|---|
| /users | sí | sí | parcial | sí | sí | sí |
| /users/3/edit | no | sí | no | sí | sí | parcial |

## Hallazgos
(bloques, de mayor a menor severidad)

## Decisiones de diseño
(bloques DD, máximo tres)

## Librerías recomendadas
| Qué resuelve | Opción | Ya instalada | Pantallas |

## No verificado
- Estado de error de /users: la lista llega con la página, no hay petición que interceptar.

## Valores restaurados
- /settings · «Enviar recordatorios»: se apagó y se volvió a encender.

## Quedó creado
- Nada.

## Para quien implementa
(prompt «implementar» de prompts.md, ya rellenado)
```

Un flujo agrega su tabla de `flows.md` y el conteo antes de «Hallazgos».

`Visión` dice cómo se vio la captura: `archivo | inline | subagente | no disponible`, y los tres detalles de la prueba de visión: botón principal (color y posición); zona vacía más grande; elemento desalineado o pegado, o «ninguno». Con `no disponible` no lleva detalles y todo hallazgo visual va a «No verificado».

`Evidencia` contrasta los archivos de la pasada con la tabla de Cobertura. Si `<n> pantallas` en la línea `Evidencia` es menor que las pantallas auditadas del encabezado, las que faltan van en `Incompletas`.

## Bloque de hallazgo

Se escribe para que otro modelo lo ejecute sin más contexto.

```
### H-012 · R4 Contenedor angosto o acciones de página desalineadas · Media
Pantallas: /users/create, /users/3/edit, /tenants/create
Rol y viewport: admin · 1440
Componente de origen: resources/js/.../UserFormFields.tsx
Qué pasa: el formulario ocupa el 42% del ancho útil y «Volver» queda en el borde de la ventana.
Captura: shots/users/users-create-default-1440.png
Fuente: ambas
Propuesta: dos columnas desde escritorio; «Volver» sobre el título, en el borde izquierdo del formulario.
Criterio de aceptación: `width.emptyRatio` menor a 0.30 a 1440; «Volver» y el formulario comparten el borde izquierdo.
No tocar: textos, validaciones, props.
Veredicto: [ ] aprobar  [ ] ajustar  [ ] descartar
Nota del usuario:
```

- El encabezado lleva el ID y el nombre de la regla copiados de las tablas de `SKILL.md`, y la severidad; en cobertura, la letra y su nombre (`E Estados`, `C Consistencia`, `A Accesibilidad básica`, `Bug Consola y red`). Si el nombre no describe lo que pasa, la regla está mal elegida.
- `Pantallas` lista solo donde el problema se comprobó. `Captura` es una imagen donde el problema se ve.
- IDs `H-001`… únicos en toda la auditoría, no por módulo. No se renumeran ni se reusan.
- `Fuente` dice quién detectó el hallazgo: `captura` (solo visible en la imagen: contraste, jerarquía, encimado, recorte), `medición` (solo en el DOM, `checks.md`, consola o red) o `ambas`. Un hallazgo visual sin captura abierta no entra.
- `Componente de origen` se deja como «no ubicado» si no se encontró. No se adivina.
- `Criterio de aceptación` es medible o visible en una captura. «Se ve mejor» no sirve.
- El criterio de aceptación se comprueba solo; si depende de que otro hallazgo se aplique primero, lo dice con su ID.
- La propuesta es una sola decisión; nunca condicional (si X haz A, si no B).
- Una causa, un hallazgo. Si la propuesta lista cambios que se pueden aprobar por separado, son hallazgos separados.
- `No tocar` nombra lo que el cambio no debe mover.
- Un hallazgo que ya existe en otro módulo no se duplica: se agrega la pantalla a su lista y este reporte lo cita por ID.

## Bloque de decisión de diseño

Va en «Decisiones de diseño» de `<módulo>.md`, después de «Hallazgos».

```
### DD-01 · <qué se decide>
Pantallas: /login
Captura: shots/auth/login-default-1440.png
Por qué: <la frase de quién y para qué, o la regla que no alcanza>
Opción A: <cambio concreto>
Opción B: <cambio concreto>
Recomendada: A — <motivo en una línea>
Elección: [ ] A  [ ] B  [ ] dejar igual
Nota del usuario:
```

- Sin severidad y fuera del conteo del Resumen.
- Si las pantallas de la decisión tienen públicos distintos, «Por qué» nombra a cada uno y cada opción dice qué ve cada uno.
- Dos opciones concretas, ninguna con datos que el sistema no tiene ni con datos de la plataforma en una pantalla sin sesión.
- Máximo tres por módulo.
- IDs `DD-01`… únicos en toda la auditoría.
- No se implementa nada sin elección marcada.

## `index.md`

Se reescribe al cerrar cada corrida.

```
# Auditoría · <AAAA-MM-DD>

Progreso: 3 de 7 módulos

## Top 5
(los cinco con más efecto: severidad, luego número de pantallas)

## Todos los hallazgos
| ID | Regla | Severidad | Módulo | Pantallas | Veredicto | Estado |

## Decisiones de diseño
| ID | Módulo | Elección |

## Librerías recomendadas
## No verificado
## Para quien implementa
```

`Estado` queda vacío hasta la re-auditoría.

## `reaudit.md`

```
# Re-auditoría · <AAAA-MM-DD>

| ID | Veredicto | Resultado | Antes | Después | Qué falta |
|---|---|---|---|---|---|
| H-012 | aprobar | parcial | shots/users/users-create-default-1440.png | shots/users/users-create-default-1440-after.png | /tenants/create sigue al 42% |

## Regresiones
## Para quien implementa
(prompt «implementar» limitado a los IDs abiertos o parciales)
```

`Resultado`: `cerrado`, `parcial`, `abierto`. Un hallazgo con varias pantallas es `cerrado` solo si todas cumplen.

Las decisiones de diseño con elección van en la misma tabla con su ID `DD-…`; en `Veredicto` va la opción elegida.
