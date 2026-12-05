# Prompts de relevo

La skill entrega estos prompts ya rellenados al cerrar cada modo. El usuario los pega en el modelo siguiente sin redactar nada. Cada uno apunta a un archivo; no repite su contenido.

Rellena todo lo que va entre `<>`. Lo que no sepas se deja como `<completar>` y se le dice al usuario qué falta.

## Arranque (primer uso, sin inventario)

```
Carga la skill gian-screen-audit y corre el modo inventario.

Repo: <ruta relativa o nombre del repo>. Corre desde su raíz.
Roles:
- <rol>: <URL con puerto>. Entrada: <sesión abierta | te doy las credenciales en el chat>.
Viewports: 1440<; otros y en qué módulos>.
Salida: .audits/<AAAA-MM-DD>/ y nada fuera de esa carpeta.
Prohibido: <prohibiciones del proyecto>.

Al terminar dime la ruta de inventory.md, cuántas pantallas por rol y el orden de módulos que propones.
```

## Auditar

Se imprime al cerrar `inventario` y al cerrar cada `auditar` mientras queden módulos pendientes.

```
Carga la skill gian-screen-audit.
Lee .audits/<AAAA-MM-DD>/inventory.md y audita el módulo <módulo>.
Roles y entrada: <igual que en el inventario>.
Guarda todo en .audits/<AAAA-MM-DD>/ y nada fuera de esa carpeta.
Prohibido: <prohibiciones del proyecto>.

Al terminar dime la ruta del reporte, cuántos hallazgos por severidad y qué quedó sin verificar.
```

Para un flujo se agrega la escritura declarada:

```
Audita el flujo <nombre> completo con references/flows.md.
Escritura permitida: <qué, con qué dato de prueba>. Detente en <paso>. No confirmes.
```

## Implementar

Se imprime al cerrar `auditar` y queda escrito en «Para quien implementa» del reporte.

```
Lee .audits/<AAAA-MM-DD>/<módulo>.md.
Implementa solo los hallazgos con veredicto aprobar o ajustar, uno por cambio.
En los de ajustar manda la nota del usuario sobre la propuesta.
Respeta "No tocar". Si un hallazgo nombra varias pantallas, corrige el componente de origen, no cada pantalla.
No instales librerías que el reporte no marque como aprobadas.
Implementa también las decisiones de diseño con elección A o B marcada, tal como dice la opción. Las que no tengan elección no se tocan.
No marques nada como cerrado: eso lo decide la re-auditoría.

Al terminar lista los IDs que tocaste y los que no pudiste, con el motivo.
```

Antes de entregarlo, recuérdale al usuario que marque los veredictos en el archivo. Sin veredictos no hay nada que implementar.

## Re-auditar

Se imprime junto al anterior.

```
Carga la skill gian-screen-audit en modo re-auditar sobre .audits/<AAAA-MM-DD>/<módulo>.md.
Roles y entrada: <igual que en la auditoría>.
Guarda todo en .audits/<AAAA-MM-DD>/.

Al terminar dime cuántos quedaron cerrados, parciales y abiertos, y las regresiones.
```
