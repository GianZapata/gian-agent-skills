---
name: gian-how-i-code
description: "Estándar oficial de Gian para implementar, auditar, migrar y consultar features. El núcleo vale en cualquier stack. Usar para contratos API, endpoints, Actions, Jobs, comandos, forms, tables, dialogs, SFC Vue, enums y mejoras de stack."
license: Apache-2.0
metadata:
  author: gian
  version: "1.4.77"
---

# gian-how-i-code

Estándar oficial, autocontenido y ejecutable de cómo programa Gian. El núcleo vale en cualquier stack; Laravel, React y Vue son adaptadores documentados. Python, Node y Angular tienen filas en `01`. Funciona como manual humano y contrato de agente.

## Activation Contract

Usar en toda tarea de desarrollo que el workflow carga: crear, editar, alinear, auditar o migrar features; consultar el estándar; contratos API + molde; forms/tables/dialogs; SFC Vue; evaluar mejoras de stack. No queda opcional por no haber dicho “mi estilo”.

No usar como única skill para: explicación genérica de React/Vue/Angular/Laravel/Node sin aplicar el estándar; infra Docker/CI pura; CV/LinkedIn u otros dominios ajenos.

## Hard Rules

- Idioma de hallazgos, propuestas y reportes: **español**.
- Alcance al tocar código: la unidad de `01` §Unidad que se alinea al tocar. La función, método, componente o hook completo que contiene una línea añadida o cambiada, más los imports del archivo; en reglas de `10`, el campo. El resto del archivo no se migra.
- Cierre de Implementar: MUST seguir `21` §Implementar. Sin ese cierre la tarea no está terminada.
- Revisión de diseño (`22`): en toda implementación se lee cada archivo tocado completo. Un Alto en lo escrito o tocado se corrige antes de cerrar. Lo que está fuera de la unidad tocada no se edita: se reporta con propuesta. Dos apariciones del mismo bloque ya son hallazgo (Media si es lógica o regla, Baja si es forma). No se abren archivos vecinos para buscar más.
- Corregir hallazgos de una auditoría (HARD): un Alto/Media se pospone **solo** por decisión de producto o por un PROP que cambia la UX o el contrato. No son razones para posponer: «archivo grande», «el componente no queda en verde», «quitar esto mete la función entera al self-check». Si `tsc`/ESLint pasan, se corrige. Si la corrección amplía el alcance del self-check de `gian-ts-style` (función tocada), primero va un commit `style(<scope>)` que deja esa función en 0 y después el commit de la corrección; nunca se deja el hallazgo abierto por eso. Excepción: si lo que deja la función en rojo es la misma regla del hallazgo (p. ej. `usememo-explicit-generic` al tipar memos de H-020), estilo y corrección van en un solo commit con su H-NNN. «tsc + ESLint + self-check en 0» no prueba que el cambio sea correcto: cada corrección se revisa contra sus consumidores.
- Ejecución de correcciones de auditoría (HARD): de corrido, sin pausas ni reportes intermedios; el único reporte es el cierre, cuando todo H tiene «Estado:» final. Una decisión de producto o PROP no detiene la pasada: se anota en el reporte como «Pendiente — decisión: <pregunta concreta>» y se sigue con el siguiente H. Una corrección que falla dos veces (tsc/ESLint/self-check) se revierte (`git restore`), se anota «Bloqueado — <causa observada + comando>» y se sigue; nunca se commitea rota. Contexto lleno → resumir avance en el reporte (tabla de estados + siguiente H) y continuar. Orden: regresiones, Alto, Media, Baja. Cierre único: tabla H → estado → commits, preguntas de producto (una por línea con su H), bloqueos, «Feedback para la skill». Un commit hace una sola cosa: un refactor de otro hallazgo va en su propio commit con su H-NNN.
- Estilo del lenguaje: si el cambio escribe PHP, MUST leer `gian-php-style`; si escribe `.ts`/`.tsx` o `<script setup lang="ts">`, MUST leer `gian-ts-style`. Se aplican en el hunk y el cierre los nombra (`21` punto 2). No depende del bootstrap del harness.
- No leer todas las `references/`; la matriz de routing decide cuáles se leen. Las que marca se leen y se aplican.
- No migrar el repo entero en silencio; solo alcance aprobado.
- No instalar deps ni tocar lockfiles/manifests sin OK explícito.
- Auditoría no modifica código ni manifests.
- El conocimiento vive en esta skill; no depender de skills externas como autoridad, **excepto** formato visual PHP → `gian-php-style`, formato visual TS/TSX → `gian-ts-style`, y composición, densidad y jerarquía de la UI visible → `gian-development-workflow/references/visual-quality.md`.
- El lenguaje no apaga el estándar. Núcleo (nombres, helpers, enums, contratos, errores, display) vale en cualquier stack. Un capítulo de stack solo documenta el adaptador. Ver `01`.
- Vue: `<script setup lang="ts">` inline en el `.vue`. Sin `src`. El script solo declara macros (`defineProps` / `defineEmits` / `defineModel`), imports y la llamada a `composables/useThing.ts`. Computed, handlers, `watch` y llamadas al service no se acumulan ahí. Sin `defineComponent`. `25` es el delta; no reemplaza el núcleo.
- Tests/contratos ejecutables del repo no se rompen para imponer estilo.
- Tests siguen al requisito, no al borrado (`17`). Si el requisito desaparece: borrar el código y sus tests exclusivos; no agregar un test de "ya no existe". Si sigue: conservar o adaptar sus tests. Si la eliminación crea una garantía vigente: probar esa garantía.
- String enum (TS) para conjuntos cerrados. PHP: backed Enum; en State Machine string-based (`asantibanez`), constantes `public const` como fuente única — ver `07`. `Record<Enum, V>` en mappings FE exhaustivos. Membresía 2+: `.includes()` / `in_array(..., true)` / `in (A, B)` en Python, no `=== || ===` — ver `07`.
- Ownership **antes** de declarar `type`/union/enum/mapping: `APP_OWNED` \| `LIBRARY_OWNED` \| `EXTERNAL_GENERATED` \| `UNION LEGÍTIMA` — ver `07`. Antes de crear un enum, buscar en `enums/` de la feature uno con los mismos valores; si existe, se usa ese. Si el valor es de una entidad de otra feature (estado de contrato en el dashboard central), se usa el enum y el `statusMeta` de la feature dueña y el payload se tipa con ese enum; prohibido el `Record<string, string>` local. Lo verifica `gian-ts-style` `assets/self-check.mjs` (`enum-ownership`, `library-shadow-type`, `named-interface`, `interface-object-shape`, `display-meta-location`, `parallel-meta`).
- `APP_OWNED` cerrado y nombrado (incl. modos/estados de UI de feature) MUST ser string enum. Las únicas excepciones son las de `07` §Excepciones. `LIBRARY_OWNED` → tipo oficial de la lib; prohibido el shadow type.
- Memoización React según `23` (A–E): no ceremonial (A); STYLE_GIAN multi-rama (C) y MRT/`11` (E) sí. C incluye un ternario o un booleano que junta 3+ partes con `&&` / `||`, aunque tenga dos resultados: `useMemo` + `if` + early return. Todo `useMemo` lleva genérico explícito (`useMemo<boolean>`, `useMemo<string | null>`). Antes de quitar un `useMemo` (HARD): seguir el valor y todo lo que se deriva de él hasta sus consumidores (`rg` de la prop en los hijos). Si un objeto o array termina en el array de dependencias de un `useEffect`/`useCallback`/query key, aunque sea en un hijo, es caso E y se queda; quitarlo es Alto (p. ej. `settings` nuevo en cada render → `useEffect(() => reset(...), [settings])` del hijo borra lo que el usuario escribió). Un valor aleatorio (faker, `Date.now()`, `crypto`) nunca se recalcula por render.
- Styling (adaptador React, `04`/`23`): Tailwind-first cuando existe una utility o un token bridge real equivalente; `cn()` cuando las clases se componen o varían por estado/props runtime; sin constantes locales `*_SX` / `get*Sx` ni strings de clases (`const cardClass = '…'`): las clases van inline y, si el bloque se repite, se extrae un componente; template literal, concatenación, ternario o join en `className` → el `cn()` del repo, sin crear otro ni importar `clsx`/`twMerge` directo; `sx={(theme) => ({ … theme.palette })}` como escape hatch sin equivalencia limpia; `useTheme()` solo si el theme sale de `sx`. En otro stack, las clases se componen con el mecanismo del framework. No se exige `cn()`, MUI ni `sx`.
- Comentarios `ADAPTAR` solo en templates de `assets/`; eliminarlos al materializar código productivo. Template-only `ADAPTAR` MUST resolverse o quitarse al instanciar; MUST NOT sobrevivir en código de producto.
- Validación user-facing (núcleo): cada regla del borde tiene un mensaje de dominio, y el 422 llega por campo a la UI existente. Cobertura semántica regla→mensaje. En Laravel: FormRequest con `messages()`, y `attributes()` siempre que un mensaje resultante contenga `:attribute` con un nombre de columna o una clave interna; no se da por terminado solo con `rules()`. En Python: el body model de Pydantic, con un handler de `RequestValidationError` que devuelve el mismo copy. En Node: el schema del handler — ver `01`/`05`/`10`/`14`.
- Store/Update de una entidad (`05`): reglas y mensajes en una base abstracta `<Entity>Request`; Store y Update solo implementan `presence()`. Prohibido el loop que inyecta `sometimes`/`required` y el trait para ese par. Un trait de reglas solo vale para un bloque compartido entre entidades distintas.
- Helpers genéricos (HARD, `04`/`07`): una función que no depende del dominio (medir una imagen, formatear bytes, descargar un blob) va en `shared/helpers/<eje>.helper.ts` dentro de la clase del eje con métodos estáticos (`FileHelper.exceedsImageDimensions(file, maxPx)`), no como función suelta en `features/<f>/helpers` ni con el nombre de la feature (`imageExceedsTowerDimension`). Si dos features usan la misma regla (límites de imagen), la regla va en el dueño común (`shared/constants` o el helper del eje); que `settings` importe de `features/towers/constants` es hallazgo Media. En un archivo de constantes, un solo estilo de nombre (`UPPER_SNAKE` para valores) y un registro por variante (`{ logo: { maxBytes, label }, cover: {...} }`) en vez de N constantes gemelas.
- Forma de un helper (HARD, `04`/`07`): todo archivo en `helpers/` se llama `<eje>.helper.ts` y exporta **una** clase `<Eje>Helper` con métodos `static` (`SettingsHelper.toBankValues(settings)`, `CentralTowerMapHelper.clampView(view)`). Sin funciones, constantes ni tipos exportados sueltos: constantes → `constants/`, tipos/interfaces → `types/`, lo interno → `private static`. Antes de crear uno, buscar si el método ya existe en otra clase (`rg`): un duplicado (`downloadBlob` junto a `FileHelper.download`) se borra y se migran sus usos. Un helper nuevo o tocado en el cambio ya cumple; en auditoría, uno no tocado con funciones sueltas o sin sufijo es Baja, uno nuevo es Media.
- Valores (núcleo, `23` §Valores): antes de declarar una constante o un literal de negocio, buscarlo (`rg`). Una sola fuente: helper de eje (`DateHelper.DEFAULT_BUSINESS_TIMEZONE`) > constantes globales > `features/<f>/constants/`. Sale del archivo si ya existe, si se usa en 2+ archivos o si es configuración de negocio; una constante de UI de un solo archivo se queda local. Drift entre fuentes = Alta y se corrige a un solo valor (el usuario decide cuál; datos guardados no se migran). Constante sin consumidores → borrar. Misma función local en 2+ archivos → un hallazgo por grupo (`23` §Duplicación); en repo completo, inventario y comparación entre archivos de `24` §4.1 y cobertura por eje (§4.2). Conjunto cerrado repetido (`'MXN'`) → enum (`07`). Copy que repite un valor se interpola. Función del eje de un helper existente → método del helper. El formato inline (`toFixed`, `toLocaleString`, `Intl.*Format`, bytes→MB) también va al helper del eje (`23` §Formato inline).
- Contraste con el backend (HARD, `23` §Contraste con el backend): siempre que se toque un valor que codifica una regla del servidor (límite, MIME, dimensiones, required, longitud, rango, caso de enum, default), se corrobora contra el FormRequest/config/enum de la API en ese mismo cambio y se cita `archivo:línea`; sin acceso, «sin verificar» (no es OK). Paridad campo a campo, enums exhaustivos, defaults iguales, una sola fuente exportada en el front. Front permite lo que el backend rechaza o valor distinto = Alta. Se alinea al dueño; si el backend está mal y no es parte de la tarea, follow-up cruzado. Cierre con la línea `Contraste backend` (`21`).
- Efectos (`12` §Efectos): solo para sincronizar con algo externo (DOM, suscripciones, timers, APIs del navegador). Valor derivado → render; reset al abrir → `{isOpen && <X />}` o `key`; reset por evento o aviso al padre → en el handler.
- Casts (`23` §Casts): prohibidos `as any`, `as unknown as` y `as never`; se corrige el origen (en forms, genéricos `z.input`/`z.output` de `useForm`). Excepción solo con comentario.
- URLs blob (`23` §URLs blob): descarga con `FileHelper.download(blob, name)`, preview con `useObjectUrl(file)`; `createObjectURL`/`revokeObjectURL` a mano fuera de esas piezas es hallazgo Media.
- Composición (núcleo, `04` §Composición, `23` §Lógica en JSX): un `.map` con lógica local, handlers o JSX largo → componente (`<XRow>`). Bloque JSX igual 2+ veces → componente con prop de variante. 3+ secciones independientes → componentes de sección. Con 2+ subcomponentes privados → carpeta `<Comp>/<Comp>.tsx`, **sin `index.ts`**; si tu cambio deja un archivo con 2+ componentes privados, lo vuelves carpeta en ese mismo cambio, aunque no los hayas escrito tú. Cada subcomponente vive en la carpeta de su ancestro común más cercano, en todos los niveles (`04` §Dónde vive cada subcomponente); lo público queda fuera. Una función que solo usa ese árbol queda privada en el padre, no en `.util.ts`; si devuelve JSX, es componente. Derivación repetida → helper; expresión larga → `const` (A/B); `useMemo<T>` solo para 3+ ramas o condición/booleano de 3+ partes (C), nunca para concatenar.
- Query como prop (`13` §Pasar una query a un componente): si un componente usa 2+ piezas de la misma query (estado, error, retry, data), recibe el objeto completo `UseQueryResult<T, CustomError>`, sin `Pick`. Si el padre elige entre dos queries, elige el objeto una vez. Solo los componentes genéricos de `shared/` reciben primitivos.
- Display FE: metadata exhaustiva en una propiedad pública `static readonly Record<Enum, Meta>` de `<entity>.helper.ts`; getter de `label` con `i18n.t()` para resolver el locale al leer; `getXMeta(Enum | null | undefined)` con `unknownMeta` y resolver privados. Si el valor puede ser `null`/`undefined`, el consumidor MUST llamar a `getXMeta()`. El acceso directo al Record solo vale con enum garantizado o al iterar. No ampliar a `string`, usar casts ni fallbacks para ocultar drift. If-chain ad-hoc en el componente con `t()`. Prohibido `*.display.config.ts`, inyectar `TFunction`, `labelKey` diferido — ver `07`/`08`/`15`.
- Contrato de lectura (núcleo): el serializer no dispara queries; las relaciones se cargan antes, sin N+1. En Laravel: `new XResource($this->whenLoaded('rel'))` / `::collection($this->whenLoaded('rels'))`, sin callback `fn() => new X($this->rel)` salvo lógica extra — ver `06`. En Python: `response_model` o un serializer sobre datos ya cargados.
- Mutaciones: IDs de ruta nunca se mezclan con el DTO del body. 1 ID: `(id, data: TDto)`; 2+: `(params, data: TDto)`. El DTO sale de un schema nombrado; en TypeScript ese schema es Zod, en Python un body model de Pydantic. El envelope `*Variables` es del adaptador React Query o Vue Query (`13`). UI no arma FormData — ver `13`/`10`/`23`.
- Campo de formulario (`10`): al tocarlo, nombrar qué representa. La tabla de `10` es ejemplo, no el universo. Se aplica lo que no rechaza un valor que hoy pasa. Lo que puede rechazar datos guardados o cambiar el contrato se propone. El control sigue al dato, al número de opciones y al contexto donde se muestra (`31`): en un formulario nuevo se aplica; en uno existente se propone. Al crear o editar un campo, evaluar si una ayuda de captura ahorra trabajo, anticipa un problema o muestra la consecuencia. Evaluar es obligatorio y deja evidencia: por cada campo creado o editado, el cierre (`21`) lista la ayuda evaluada, si se aplicó, se propuso o se descartó, y el motivo en una línea. Implementar no es obligatorio: solo si el repo ya tiene lo que esa ayuda necesita, el alcance lo autoriza y no pisa un valor guardado ni una corrección manual. Si falta capacidad, proponer (`19`). No exigir a la vez catálogo, endpoint y debounce. Que la ayuda exista no autoriza publicarla.
- Superficie de captura (`10`/`15`): que el sistema compruebe, calcule o limite no se publica por eso. El estado normal y el éxito no se anuncian con texto. Icono de estado solo en una comprobación asíncrona sobre el valor completo: carga mientras consulta, verde si está libre, rojo si no. En cualquier otro caso no se pone icono. En reposo, o si el valor ya guardado sigue siendo el normal, no se pone nada. El fallo que hay que corregir sí lleva el mensaje. No se agrega un botón de comprobar si el campo ya consulta, ni un segundo envío al lado de Guardar, salvo que el usuario pidió esa acción. El título de una sección no repite la etiqueta de su único campo. Prohibido el descargo: "Solo presentación", "Guardar no convierte", y explicar qué no hace el sistema. Prohibido el texto explicativo no pedido: `helperText`, caption, tooltip o párrafo que describa qué es el campo, cómo se calcula o a dónde se suma, ni calificativos en la etiqueta como "(Admin)" o "(opcional)". Implementar es implementar; un texto de ayuda solo entra si el usuario lo pidió. Que el componente ya tenga uno no es motivo para imitarlo en el campo nuevo. Si en la misma pantalla hay otros campos con ese texto que la tarea no toca, se listan al cierre (`21`) y se pregunta si se quitan; no se editan sin respuesta. Al tocarlo, se quita ese adorno y no se sustituye por otro texto. Si el usuario pidió solo analizar, se propone y no se edita.
- Caso de uso backend (`05`): al crear, modificar o auditar un endpoint, Action, Job o comando, la Action garantiza el caso desde las entradas previstas, aunque tenga una línea. Reutiliza Policy, modelo y constraint. No duplica validaciones sin mirar consumidores. En implementación autorizada, pone las protecciones que el contrato ya exige. Si falta una regla de negocio, plantea esa decisión y sigue con lo independiente. Auditar no modifica.
- Laravel (`05`): antes de crear un archivo, decidir el lugar. No agregarlo a `Support` porque la carpeta ya existe. Config, modelo, enum, helper de un eje ya cohesivo, método privado, fixture, o adaptador si la integración exige o consume la clase (config, factory, contenedor o `new`). No se crea una clase solo para agrupar variables. Una clase existente que solo declara constructor no se borra por eso: mirar consumidores, herencia e invariante. Estar en `Support` es desviación de convención. La gravedad depende del impacto, la frecuencia y el riesgo sustentados por evidencia (`18`, `24`). La Action dueña delimita la transacción. `CustomException` se lanza, no se retorna. No migrar un `Support` existente en silencio.
- Carga con forma (`15`/`04`): toda superficie que espera datos (tabla, lista, tarjeta, ficha, drawer, form de edición, gráfica) muestra skeleton con su forma. Prohibido el spinner solo y cualquier texto de carga («Cargando…», «Loading…») como placeholder visible.
- Orden del cuerpo (`04`, `26`): en un componente, hook o composable, dependencias que no leen estado local, estado, hooks que leen ese estado, variables derivadas, funciones, y los efectos al final, antes del `return`. Los casos dentro de cada slot, y el orden de un método PHP o de una función plana, están en `26`. Si el edit entra en esa función, se reordena. El otro método o el otro componente del archivo no. Imports o la interface de props no disparan el reorden.
- Copy visible (`15`): el texto se juzga por audiencia y función, no por una palabra prohibida. Un término del dominio (`API key`, `PDF`, `URL`) se conserva. Un `message` de `abort()`, excepción o JSON que el cliente puede mostrar es copy: se escribe con las palabras de quien lee. Un nombre interno que para esa persona no significa nada (laboratorio, lab, flag, módulo) no se publica. Si la frase se queda, nombra su tarea. Al detectar copy que habla al operador, pide algo que esa persona no puede hacer, o atribuye causa o plazo sin evidencia, se corrige directo y después se informa qué cambió. Se conserva la operación real, el idioma del usuario y los códigos. Si el usuario pide solo analizar o no modificar archivos, se propone y no se edita.
- Entorno ≠ producto (`01`/`08`/`15`/`17`). `npm run dev`, el test runner, `NODE_ENV`, `import.meta.env`, `APP_ENV` y `APP_DEBUG` no son un modo de producto: la lógica, el copy y las validaciones son los oficiales. Prohibido chip, banner o texto "Test mode" / "Testing mode" (y equivalentes), y prohibido ramificar labels o mensajes por ese entorno. Al tocar un archivo que lo tenga: borrar ese código; si el archivo existe solo para anunciarlo, borrar el archivo. No restylarlo ni dejarlo condicionado. Excepción solo si el contrato ya trae el flag y el requisito de este hilo pide mostrarlo. Auditoría: hallazgo Alto, sin editar.
- Valor fijo de prueba (`15`). Si piden un teléfono, correo, id o URL fijo para que la integración salga por ahí, y ese valor no es el del registro: va en el request, el dial o la config. La pantalla sigue mostrando el registro. Prohibido el aviso, toast, helper o nota que nombre el desvío o dé el guion de la prueba ("Llamada ordenada a +52…", "Contesta y di bueno", "Este registro se redirige a …", "Número de prueba"). Al tocarlo: quitar el texto y el estado que solo existe para mostrarlo; el cableado se queda. Excepción solo si en este hilo pidieron mostrar ese destino.
- Referencia ≠ producto (`15`/`08`). Un HTML exportado, una captura, un Figma, una spec o un plan aportan composición, orden, tokens y datos de ejemplo. Su texto de andamiaje no es copy: nombre o estatus de la referencia ("oficial", "v2", "final"), fase ("Próxima fase", "Próximamente", "Fase 2"), origen del dato ("Mock", "Muestra", "Periodo de muestra", "Demo"), dueños o fechas de entrega, notas para quien implementa. El título nombra la tarea de quien usa la pantalla. Sección sin contrato de datos: se monta como las demás, con los valores en una sola constante de la feature y `// TODO(datos): <endpoint, campo o contrato que falta>`, sin nombres de personas; la pantalla no anuncia el hardcode. Fuera de alcance (export, PDF, acción de otra fase): no se monta, ni deshabilitado ni "Próximamente". Detectar, implementar igual y avisar: la falta de datos no bloquea y no se pregunta; el plan y el cierre listan *Sin datos todavía* (en el cierre con `archivo:línea` de cada `TODO(datos)`) y *Texto de la referencia que no publiqué*, aunque nadie lo pida (`21`). Si el plan pide publicar el rótulo, no se obedece. Al tocar un archivo que lo tenga, se quita. Excepción solo si este hilo pide mostrarlo. Auditoría: hallazgo Alto, sin editar.
- **Pantalla coherente**: lo que la pantalla dice coincide con lo que hace. Cada acción con texto lleva a la pantalla, filtro y cantidad que nombra; los textos nombran lo que significa para quien lee, no el mecanismo; una tabla resumen no pasa de 5–6 columnas ni de 2 líneas por celda (`30`).

## Autoridad y precedencia

1. Instrucción explícita del usuario en el hilo.
2. Contratos ejecutables del repo (tests, tipos, schemas, HTTP, migraciones, versiones).
3. Esta skill como estándar objetivo en toda tarea de desarrollo que el workflow carga. No solo cuando el usuario dice “mi estilo”.
4. Convenciones locales del repo (contexto; divergencias = hallazgos).
5. Buenas prácticas genéricas solo como Propuesta.

El molde canónico define la estructura objetivo FE/BE. `16` se carga si el inventario de Fase 0 detecta `stancl/tenancy`, conexiones central/tenant o fetchers por scope.

## Modos

| Modo | Señales | Edita código |
|------|---------|--------------|
| Implementar | crear feature, seguí mi estilo | Sí (alcance nuevo) |
| Auditar (feature) | audita esta feature / este módulo | No |
| Auditar (repositorio completo) | audita todo / el proyecto / el repo / full audit | No |
| Auditar + aplicar | audita y migra / aplica H-00x | Sí (lotes aprobados) |
| Consultar estándar | ¿cómo suelo…?, ¿enum o union? | No |

Alcance **repositorio completo** → protocolo `24` (coverage ledger + gate). Prohibido muestreo como cierre.
## Decision Gates

| Situación | Acción |
|-----------|--------|
| Toca repo | Fase 0 discovery → clasificar → cargar references |
| Repo Vue, Angular, Node, Python u otro stack | Núcleo (`01`, con su fila de stack) + el delta del stack si existe (`25` en Vue). No heredar la API React/MUI que el repo no usa. No saltarse nombres, helpers, enums ni contratos |
| Gap u oportunidad de mejorar stack, tipado, linting o abstracción | Aplicar **Evaluación de mejoras de stack** (`19`); comparar solución actual, mejora interna y librería externa; no instalar sin aprobación |
| Divergencia vs molde | Hallazgo en `18-migrate-audit.md` |
| Hook custom o archivo `use-*` / `use_*` | `04` Naming: camelCase `useX`; rename en alcance; no barrels `<entity>.queries.ts` |
| Variante con store de UI / drawers / fetchers por scope | `20-variants.md` + `09` |
| Fase 0 detecta `stancl/tenancy`, conexiones central/tenant o fetchers por scope | `16-multi-tenant.md` |
| Solo pregunta de estándar | Modo Consultar; citar `references/…` |
| Chip, banner, texto o validación por dev/test ("Test mode", "Testing mode") | Implementar o tocar el archivo: borrar ese código; archivo que solo anuncia el entorno: borrar el archivo. Auditar: hallazgo Alto, no editar (`08`/`15`/`17`) |
| Estado de captura, ayuda, botón extra o descargo junto al campo | No publicar el éxito ni el estado normal. Icono solo en comprobación asíncrona del valor completo. Al tocar, quitar el adorno; no sustituirlo por otro texto (`10`/`15`) |
| Valor fijo de prueba que no es el del registro (teléfono, correo, id, URL) | Cablearlo en el request, el dial o la config. No publicarlo ni explicar el desvío. Al tocar, quitar el aviso; el cableado se queda (`15`) |
| Implementar desde HTML, captura, Figma, spec o plan de referencia | Título por la tarea. Sin rótulo de referencia, fase ni muestra. Sección sin datos: constante + `TODO(datos)`, nada visible. Fuera de alcance: no se monta. Avisar ambas listas en el plan y en el cierre (`15`/`21`) |
| Trait nuevo, o un trait que se toca | Lugar del archivo en `05`; cuándo usarlo en `22` |
| Store y Update de la misma entidad, o trait/loop que comparte reglas | Base `<Entity>Request` + `presence()` (`05`). Trait solo entre entidades distintas (`05`/`22`) |

## Execution Steps

### Fase 0 — Descubrimiento (antes de diseñar/auditar/editar)

1. Identificar raíz y alcance del repo.
2. Leer AGENTS.md / docs locales relevantes (contexto).
3. Detectar framework, versiones, package manager, deps, estructura, patrones equivalentes, comandos de validación y tenancy (`stancl/tenancy`, conexiones central/tenant, fetchers por scope).
4. **Inventario por capacidad** (`02`): fechas, HTTP, errores, server state, forms, i18n. En React, contrastar con QueryClient, RHF y `cn()`. En otro stack, buscar el equivalente; no marcar “ausente” la librería React ni proponer instalarla.
5. Ejemplos de feature:
   - **Implementar** o **Auditar feature:** ≥2 features de referencia equivalentes.
   - **Auditar repositorio completo:** inventario total de features/archivos (`24`) — **no** bastan 2 ejemplos como cierre.
6. Clasificar: Compatible con el estándar | Variante reconocida | Legacy para migración | Patrón desconocido.
7. Cargar solo references necesarias (matriz abajo).

### Por modo

**Implementar:** aplicar molde en alcance nuevo; reportar bloqueos; checklist `03`/`05`/`17`; aplicar `19` cuando Fase 0 marque una capacidad como ausente o subutilizada, o cuando el código tocado reimplemente lo que cubre una dependencia instalada; cargar el estilo del lenguaje (`gian-php-style`, `gian-ts-style`); revisión `22` de cada archivo tocado; cierre de `21`.  
**Auditar (feature):** escanear vs molde; un solo `docs/pattern-audit/YYYY-MM-DD-<alcance>-auditoria.md` en la raíz git del repo auditado (ES); Hallazgos / Propuestas. Si el `.gitignore` de esa raíz no ignora `docs/pattern-audit/`, se agrega esa línea.  
**Auditar (repositorio completo):** `18` + **`24`** (inventario, barridos, gate, disposición); mismo path de reporte; ledger auxiliar opcional (su ausencia no es FAIL; no reemplaza el reporte ni el gate); sin “alineado” sin gate.  
**Auditar + aplicar:** igual + checklist/registro **en el mismo archivo**; solo ítems aprobados; sin installs no aprobados.  
**Consultar:** responder desde references; distinguir Regla / Default / Variante / Excepción / Propuesta; citar ruta.

## Routing de references

| Situación | Leer |
|-----------|------|
| Arranque / índice humano | `00-index`, `01-principles` |
| Toca repo | `02-repository-discovery` (inventario + tooling) |
| Feature FE | `03-feature-mold`, `04-frontend-architecture`, `13-data-fetching`, `15-i18n-copy`, `23-ts-style-helpers` |
| Constantes, literales de negocio repetidos, `.map` con lógica, bloques JSX repetidos, componente grande o carpeta de componente | `04-frontend-architecture` §Composición, `23-ts-style-helpers` §Valores y §Lógica en JSX, `07-types-enums-statuses` |
| Cuerpo de un componente, hook o composable | `04-frontend-architecture` (slots) y `26-function-body-order` (casos del slot). Al tocarlo, reordenar esa función |
| Método PHP o función plana `.ts` | `26-function-body-order`. Al tocarlo, reordenar esa función. El formato visual sigue en `gian-php-style` o `gian-ts-style` |
| Repo Vue / `.vue` | Núcleo (`01`, `03`, `04` Naming, `07`, `08`, `14`, `23`) + `25-vue-sfc` |
| Otro stack sin capítulo (Angular, Node, Python) | Núcleo (`01`, filas por stack). El adaptador es la API del framework; no saltar el núcleo |
| Styling MUI/Tailwind / `sx` / `cn()` | `04-frontend-architecture`, `23-ts-style-helpers` |
| UI visible: proponer, planear, crear, modificar o revisar | `gian-development-workflow/references/visual-quality.md`. Esta skill sigue mandando en contrato, stack y función. No en composición, densidad, jerarquía ni en el defecto visual dentro del alcance. |
| Display / labels / estados UI | `07-types-enums-statuses`, `08-display-conventions`, `15-i18n-copy` |
| Test mode / Testing mode / copy o chip condicionado por entorno | `01-principles`, `08-display-conventions`, `15-i18n-copy`, `17-testing-validation` |
| Declarar un `type`, unión de strings, enum, interface, `Record` o constante de opciones / labels / colores, aunque la tarea no hable de tipos; ownership; shadow MUI; membresía includes | `07-types-enums-statuses`, `08-display-conventions` (siempre) |
| cn / dayjs / utils vs helpers / memoización | `23-ts-style-helpers` |
| Memoización React (`useMemo` / `useCallback` / `memo`) | `23-ts-style-helpers` (A–E) |
| Formato visual TS/TSX (arrows, braces, JSX) | **no esta skill** — cargar `gian-ts-style` |
| Modal / drawer | `09-dialogs-drawers` |
| Forms / schema del body / tipo semántico del campo (RHF + Zod en React) | `10-forms-validation`; control y ayudas ágiles (picker, autocomplete, radio cards, slug, adornments, defaults visibles) → `31-form-controls-ux`; máscara, parser o picker que falta → `19-propuestas-stack` |
| Ayuda de captura, disponibilidad, icono de estado, botón extra o helper de descargo | `10-forms-validation`, `15-i18n-copy` |
| Mutations / ruta vs DTO / multipart | `13-data-fetching`, `10-forms-validation`, `23-ts-style-helpers` |
| Validación user-facing / FormRequest `messages` / Pydantic / 422 por campo | `01-principles`, `05-backend-mold`, `10-forms-validation`, `14-errors-feedback` |
| Tablas / filtros | `11-tables-filters` |
| State UI (Zustand, Pinia, etc.) | `12-state-management` |
| Laravel Action/Query/Resource/Request, Job o comando | `05-backend-mold`, `06-api-contracts` |
| Joins / Query Builder / SQL table aliases | `05-backend-mold` (t1/t2, st1 por nivel) |
| State Machine: transición, `recordHistory`, historial (`was`, `snapshotWhen`, `whereHasStatus`), custom properties, responsible | `05-backend-mold` §Historial de estados (API real; no inventar métodos), `07-types-enums-statuses` |
| Formato visual PHP (indent, braces, guards, arrays) | **no esta skill** — cargar `gian-php-style` |
| Contratos HTTP / envelopes / whenLoaded Resource | `06-api-contracts` |
| Errores / toasts / cliente HTTP compartido + mapper de errores (`apiFetcher` en React) | `14-errors-feedback` |
| `abort`, mensaje HTTP, o un texto que pueda mostrarse al retirar o bloquear una acción | `15-i18n-copy` |
| i18n / copy visible (títulos, descripciones, vacíos, helpers, toasts) / `t()` vs `i18n.t()` | `15-i18n-copy`, `08-display-conventions`, `10-forms-validation` |
| Valor fijo de prueba, desvío de un registro, o un aviso que nombra ese destino | `15-i18n-copy` |
| Referencia visual, mockup, spec o plan con rótulos de fase, muestra o Mock | `15-i18n-copy`, `08-display-conventions` |
| Central/tenant | `16-multi-tenant` |
| Validación comandos | `17-testing-validation` |
| Auditar / migrar (feature) | `18-migrate-audit`, `21-output-contracts` |
| Auditar repositorio completo | `18-migrate-audit`, `24-full-repo-audit`, `21-output-contracts`, `02`, `19` |
| Gap u mejora de stack | `19-propuestas-stack` |
| Repo con patrón dominante distinto del molde | `20-variants` |
| Implementar (cualquier archivo tocado) | `22-design-quality`, `21-output-contracts` |
| Calidad de diseño / traits / límites / refactor cohesión | `22-design-quality` |
| Trait (archivo) | `05-backend-mold`, `22-design-quality`, `32-backend-shared-molds` §3 |
| `CustomException`, envelope de error, activity log, state machine, job con tenant, backup/Dropbox/FilterHelper/AttachmentService/SyncPermissions, `EmailAddress`/`RfcStructural`/`Clabe` u otra regla de `app/Rules`, exports XLSX/CSV (`ExportContract`/`OpenSpout`), PDFs con Blade (`barryvdh/laravel-dompdf`), Mailables en cola, plantillas Blade de correo o colas Horizon | `32-backend-shared-molds` |
| `src/shared`, `schemas/shared`, helper o schema copiado entre paneles (`DateHelper`, `createEmailSchema`, `useExport`) | `33-frontend-shared-molds`, `23-ts-style-helpers` |
| Migración, índice, query de listado, eager load, export | `27-data-migrations` |
| Job, listener en cola, comando programado, webhook, integración externa | `28-async-jobs`, `05-backend-mold` |
| `Log::`, `catch`, acción sensible, cache, throttle o endpoint público | `29-observability` |
| Auditar o revisar una pantalla / UX; "se ve amontonado", "no se entiende", "el botón lleva a otro lado" | `30-screen-audit` + `gian-development-workflow/references/visual-quality.md` |

## Output Contract

- Implementar: el cierre obligatorio de `21` §Implementar, completo. Ningún punto se omite por ser un bug o un cambio trivial.
- Auditar (feature): un solo `docs/pattern-audit/YYYY-MM-DD-<alcance>-auditoria.md` en la raíz git del repo auditado (Hallazgos + Propuestas). Si falta, `docs/pattern-audit/` entra al `.gitignore` de esa raíz.  
- Auditar (repo completo): igual + gate/cobertura `24`; sin muestreo; sin “alineado” prematuro.  
- Aplicar: actualizar el mismo archivo (checklist + registro) + validación del repo.  
- Consultar: respuesta con cita `references/<file>.md` §sección.

## References
Ver `references/00-index.md`. Templates en `assets/`. Evals en `evals/`.

Backend Laravel: `python3 assets/self-check-backend.py <repo> [rutas]` antes de declarar hecho un módulo o una corrección (`05` §Migración).
