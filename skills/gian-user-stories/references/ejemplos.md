# Ejemplos

## Malo

```markdown
# Exportar

Como usuario quiero exportar los datos para poder usarlos.

Criterios:
- Debe ser rápido y fácil de usar.
- Agregar botón azul arriba a la derecha.
- Crear endpoint GET /export que devuelva un CSV.
- Si hay error, mostrar "Ocurrió un error, intenta de nuevo".
```

Falla en: actor genérico, "Para" vacío, criterios no verificables, UI descrita por forma, implementación en vez de comportamiento, mensaje de error inventado, sin fuera de alcance.

## Bueno

```markdown
# Exportar a CSV los pedidos filtrados

## Historia de usuario

**Como** supervisor de sucursal
**Quiero** descargar en CSV los pedidos que estoy viendo en el listado
**Para** conciliarlos en la hoja de cálculo de cierre sin copiarlos a mano

## Contexto y reglas de negocio

- La exportación respeta los filtros activos del listado.
- Un supervisor solo ve pedidos de su sucursal.

## Criterios de aceptación

### Escenario 1: exporta lo filtrado

- **Dado** un supervisor con el listado filtrado por estado "Entregado"
- **Cuando** elige exportar a CSV
- **Entonces** descarga un archivo con una fila por cada pedido del listado
- **Y** las columnas son las mismas que muestra el listado

### Escenario 2: respeta la sucursal

- **Dado** un supervisor de la sucursal Norte
- **Cuando** exporta sin filtros
- **Entonces** el archivo solo contiene pedidos de la sucursal Norte

### Escenario 3: listado vacío

- **Dado** un filtro que no devuelve pedidos
- **Cuando** el supervisor intenta exportar
- **Entonces** la acción de exportar no está disponible

## Fuera de alcance

- Exportar a Excel o PDF.
- Exportar pedidos de otras sucursales.

## Supuestos

- Límite de filas por archivo — `por confirmar`
```

Por qué funciona: actor real, beneficio concreto, un escenario por regla, resultados que se verifican, sin escenario de error inventado y con el límite que nadie confirmó puesto como supuesto.
