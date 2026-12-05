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
```

`Estado`: `pendiente`, `auditada`, `no accesible`. `Acciones con efecto` se escribe como `verbo + objeto`; dos filas con la misma entrada son candidatas a R13.

## `<módulo>.md`

```
# <Módulo> · <AAAA-MM-DD>

Pantallas: /users, /users/create, /users/3/edit
Rol y viewport: admin · 1440
Resumen: 1 Alta · 3 Media · 4 Baja

## Hallazgos
(bloques, de mayor a menor severidad)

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

## Bloque de hallazgo

Se escribe para que otro modelo lo ejecute sin más contexto.

```
### H-012 · R4 · Media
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

- El encabezado lleva ID, regla o letra de cobertura (`R4`, `D1`, `E`, `C`, `A`, `Bug`) y severidad.
- IDs `H-001`… únicos en toda la auditoría, no por módulo. No se renumeran ni se reusan.
- `Fuente` dice quién detectó el hallazgo: `captura` (solo visible en la imagen: contraste, jerarquía, encimado, recorte), `medición` (solo en el DOM, `checks.md`, consola o red) o `ambas`. Un hallazgo visual sin captura abierta no entra.
- `Componente de origen` se deja como «no ubicado» si no se encontró. No se adivina.
- `Criterio de aceptación` es medible o visible en una captura. «Se ve mejor» no sirve.
- `No tocar` nombra lo que el cambio no debe mover.
- Un hallazgo que ya existe en otro módulo no se duplica: se agrega la pantalla a su lista y este reporte lo cita por ID.

## `index.md`

Se reescribe al cerrar cada corrida.

```
# Auditoría · <AAAA-MM-DD>

Progreso: 3 de 7 módulos

## Top 5
(los cinco con más efecto: severidad, luego número de pantallas)

## Todos los hallazgos
| ID | Regla | Severidad | Módulo | Pantallas | Veredicto | Estado |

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
