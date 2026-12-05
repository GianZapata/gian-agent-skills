# Medición en la página

Un script para evaluar en el navegador (`browser_evaluate`, `page.evaluate` o equivalente). Devuelve **candidatos**, no hallazgos: cada uno se confirma en la captura antes de entrar al reporte. Corre después de la pasada visual (`SKILL.md`, paso 3), en cada viewport y en cada estado que importe (modal abierto incluido).

```js
() => {
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
  };
  const clean = (t) => (t || '').replace(/\s+/g, ' ').trim();
  const px = (v) => Math.round(parseFloat(v) || 0);
  const root = document.querySelector('[role="dialog"]') || document.querySelector('main') || document.body;
  const rootRect = root.getBoundingClientRect();

  // R4: ancho que ocupa el contenido contra el ancho útil.
  const content = [...root.querySelectorAll('input, select, textarea, button, a, table, p, h1, h2, h3, li, td, th, label')].filter(visible);
  const left = Math.min(...content.map((el) => el.getBoundingClientRect().left));
  const right = Math.max(...content.map((el) => el.getBoundingClientRect().right));
  const width = {
    usable: Math.round(rootRect.width),
    used: Math.round(right - left),
    emptyRatio: +(1 - (right - left) / rootRect.width).toFixed(2),
  };

  // R6, R10, R11: anatomía y textos de cada control.
  const controls = [...root.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]), select, textarea, [role="combobox"]')]
    .filter(visible)
    .map((el) => {
      const r = el.getBoundingClientRect();
      const s = getComputedStyle(el);
      const label = el.labels?.[0] || (el.getAttribute('aria-labelledby') && document.getElementById(el.getAttribute('aria-labelledby').split(' ')[0]));
      const helperId = el.getAttribute('aria-describedby');
      const lr = label && visible(label) ? label.getBoundingClientRect() : null;
      const sameRow = lr && lr.bottom > r.top && lr.top < r.bottom;
      return {
        label: clean(label?.textContent) || el.getAttribute('aria-label') || '',
        placeholder: el.getAttribute('placeholder') || '',
        helper: helperId ? helperId.split(' ').map((id) => clean(document.getElementById(id)?.textContent)).join(' | ') : '',
        value: el.value ?? '',
        disabled: el.disabled || el.readOnly || el.getAttribute('aria-disabled') === 'true',
        height: Math.round(r.height),
        radius: s.borderTopLeftRadius,
        padLeft: px(s.paddingLeft),
        padRight: px(s.paddingRight),
        labelGap: lr ? Math.round(sameRow ? r.left - lr.right : r.top - lr.bottom) : null,
        labelSide: lr ? (sameRow ? 'inline' : 'above') : null,
      };
    });

  // R9: textos con forma de dato interno.
  const patterns = {
    uuid: /\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b/i,
    hash: /\b[0-9a-f]{32,}\b/i,
    isoTimestamp: /\b\d{4}-\d{2}-\d{2}T\d{2}:\d{2}/,
    enumKey: /\b[a-z]+(_[a-z]+){1,}\b/,
  };
  const internal = [];
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    const t = clean(n.textContent);
    if (!t || !n.parentElement || !visible(n.parentElement)) continue;
    for (const [kind, re] of Object.entries(patterns)) {
      if (re.test(t)) internal.push({ kind, text: t.slice(0, 80) });
    }
  }

  // R3: textos repetidos dentro del mismo bloque.
  const blockSelector = 'section, form, article, fieldset, aside, [role="dialog"]';
  const blocks = [...root.querySelectorAll(blockSelector)];
  if (root.matches(blockSelector) || blocks.length === 0) blocks.unshift(root);
  const repeated = [];
  for (const block of blocks) {
    const seen = new Map();
    for (const el of block.querySelectorAll('*')) {
      if (el.children.length || !visible(el) || (el.closest(blockSelector) || root) !== block) continue;
      const t = clean(el.textContent);
      if (t.length >= 6) seen.set(t, (seen.get(t) || 0) + 1);
    }
    for (const [text, count] of seen) if (count > 1) repeated.push({ text: text.slice(0, 80), count });
  }

  // A: controles sin nombre accesible.
  const unnamed = [...root.querySelectorAll('button, a[href], [role="button"], input:not([type=hidden]), select, textarea')]
    .filter(visible)
    .filter((el) => !(
      clean(el.textContent) || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') ||
      el.getAttribute('title') || el.labels?.length || el.querySelector('img[alt]:not([alt=""])')
    ))
    .map((el) => el.outerHTML.slice(0, 120));

  return {
    viewport: { width: innerWidth, height: innerHeight },
    overflowX: document.documentElement.scrollWidth > document.documentElement.clientWidth,
    width,
    controls,
    internal,
    repeated,
    unnamed,
  };
}
```

## Cómo leer el resultado

| Campo | Umbral | Regla |
|---|---|---|
| `width.emptyRatio` | mayor a 0.30 en escritorio | R4 |
| `controls[].padLeft` / `padRight` | menor a 8 | R11 |
| `controls[].labelGap` | menor a 8 | R11 |
| `controls[].height` o `radius` distintos entre hermanos | cualquier diferencia | R11 |
| `controls[]` todos `disabled` en una vista de detalle | — | R11 |
| `controls[].helper` que repite palabras de `label` o `placeholder` | — | R6 |
| `internal[]` | cualquiera visible al usuario final | R9 |
| `repeated[]` | `count` mayor a 1 | R3 |
| `overflowX` | `true` | Bug |
| `unnamed[]` | cualquiera | A |

## Densidad y jerarquía (D1–D7)

Segundo script, aparte para no inflar el primero. Corre en la captura de viewport, después de la pasada visual. Devuelve candidatos para D1, D2, D3, D5 y D6; D4 y D7 se deciden con la captura y el contexto.

```js
() => {
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
  };
  const px = (v) => parseFloat(v) || 0;
  const clean = (t) => (t || '').replace(/\s+/g, ' ').trim();
  const textBox = (el) => {
    const range = document.createRange();
    range.selectNodeContents(el);
    const rects = [...range.getClientRects()].filter((r) => r.width > 0 && r.height > 0);
    if (!rects.length) return null;
    return {
      top: Math.min(...rects.map((r) => r.top)),
      bottom: Math.max(...rects.map((r) => r.bottom)),
      width: Math.max(...rects.map((r) => r.right)) - Math.min(...rects.map((r) => r.left)),
    };
  };
  const label = (el) => clean(el.querySelector('h1,h2,h3,h4,[role="heading"]')?.textContent || el.textContent).slice(0, 50);

  const isCard = (el) => {
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const framed = px(s.borderTopWidth) > 0 || s.boxShadow !== 'none';
    return framed && r.width > 160 && r.height > 100 && !el.closest('table') && el.children.length > 0;
  };
  const cards = [...(document.querySelector('main') || document.body).querySelectorAll('*')].filter((el) => visible(el) && isCard(el));
  const density = cards
    .filter((el) => !cards.some((other) => other !== el && el.contains(other)))
    .map((el) => {
      const r = el.getBoundingClientRect();
      const box = textBox(el);
      const used = box ? box.bottom - r.top + px(getComputedStyle(el).paddingBottom) : 0;
      return { label: label(el), height: Math.round(r.height), emptyRatio: +(1 - used / r.height).toFixed(2) };
    })
    .filter((c) => c.emptyRatio > 0.4);

  const notices = [...document.querySelectorAll('[role="alert"],[role="status"],[class*="alert" i],[class*="banner" i],[class*="notice" i]')]
    .filter(visible)
    .map((el) => {
      const s = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      const line = px(s.lineHeight) || px(s.fontSize) * 1.4;
      return { label: label(el), height: Math.round(r.height), ratio: +(r.height / (line + px(s.paddingTop) + px(s.paddingBottom))).toFixed(2) };
    })
    .filter((n) => n.ratio > 1.8);

  const tables = [...document.querySelectorAll('table,[role="table"],[role="grid"]')].filter(visible).map((t) => {
    const rows = [...t.querySelectorAll('tbody tr,[role="row"]')].filter((row) => !row.querySelector('th,[role="columnheader"]'));
    const head = [...t.querySelectorAll('th,[role="columnheader"]')];
    const headStyle = head[0] ? getComputedStyle(head[0].closest('thead,tr,[role="row"]') || head[0]) : null;
    const cols = head.map((th, i) => {
      const cells = rows.map((row) => row.querySelectorAll('td,[role="cell"],[role="gridcell"]')[i]).filter(Boolean);
      const longest = Math.max(textBox(th)?.width || 0, ...cells.map((c) => textBox(c)?.width || 0));
      const truncated = cells.some((c) => c.scrollWidth > c.clientWidth + 1 || [...c.querySelectorAll('*')].some((n) => n.scrollWidth > n.clientWidth + 1 && getComputedStyle(n).textOverflow === 'ellipsis'));
      const width = th.getBoundingClientRect().width;
      return { name: clean(th.textContent), width: Math.round(width), ratio: +(width / Math.max(longest, 1)).toFixed(2), truncated };
    });
    const used = cols.reduce((sum, c) => sum + c.width / Math.max(c.ratio, 1), 0);
    return {
      label: label(t.closest('section,article,[class*="card" i]') || t),
      spare: +(1 - used / Math.max(t.getBoundingClientRect().width, 1)).toFixed(2),
      rows: rows.length,
      colCount: head.length,
      decorativeHead: !!headStyle && (px(headStyle.borderTopLeftRadius) > 4 || headStyle.boxShadow !== 'none'),
      cols,
    };
  });

  const groups = [...document.querySelectorAll('[role="radiogroup"],[role="tablist"],[role="group"]')].filter(visible);
  const dateLabel = /fecha|rango|date|range|desde|hasta/i;
  const dates = [...document.querySelectorAll('input[type="date"],input[type="datetime-local"],[role="group"],[data-type="date"]')]
    .filter((el) => visible(el) && (el.matches('input,[data-type="date"]') || dateLabel.test(el.getAttribute('aria-label') || '') || el.querySelector('[role="spinbutton"]')))
    .filter((el, _, all) => !all.some((other) => other !== el && other.contains(el)));
  const tied = dates.map((d) => {
    const dr = d.getBoundingClientRect();
    const nearest = groups
      .filter((g) => !g.contains(d) && !d.contains(g) && !dates.includes(g))
      .map((g) => ({ g, dist: Math.abs(g.getBoundingClientRect().top - dr.top) }))
      .sort((a, b) => a.dist - b.dist)[0];
    if (!nearest) return null;
    const gr = nearest.g.getBoundingClientRect();
    return { control: label(d) || 'fecha', group: label(nearest.g), sameRow: dr.top < gr.bottom && gr.top < dr.bottom };
  }).filter(Boolean);

  return { density, notices, tables, tied };
}
```

| Campo | Umbral | Regla |
|---|---|---|
| `density[].emptyRatio` | mayor a 0.40 | D1 |
| `tied[].sameRow` | `false` | D2 |
| `notices[].ratio` | mayor a 1.8 | D3 |
| `tables[].rows` o `tables[].colCount` | menor a 3 en una tabla que no pagina | D5 |
| `tables[].decorativeHead` | `true` | D5 |
| `tables[].cols[].ratio` | mayor a 2 con otra columna `truncated` | D6 |
| `tables[].spare` | mayor a 0.50: las columnas se reparten el ancho sin necesitarlo | D6 |

- Las tarjetas se detectan por borde o sombra. Si el proyecto usa fondos planos sin borde, el script no las ve: mide el vacío a ojo en la captura y anota `Fuente: captura`.
- `tied` busca campos de fecha (input de fecha, grupo con segmentos o con etiqueta de fecha o rango) junto a grupos de botones o pestañas. Si el campo solo aparece al elegir una opción (por ejemplo «Personalizado»), elígela antes de correr el script. Otros pares ligados (búsqueda y filtros, paginación y tamaño de página) se revisan en la captura.
- D4 y D7 no tienen medición: se deciden en la pasada visual y con el código o el contrato de datos para nombrar la fuente del dato.

## Límites del script

- `enumKey` da falsos positivos con cualquier texto en `snake_case`. Confírmalo en la captura.
- `repeated` no ve la repetición entre un valor y un texto que lo contiene («empresa» y «empresa.dominio.com»). Esa se busca a ojo en la captura.
- El contraste no se mide aquí. Usa la herramienta de accesibilidad del navegador si existe.
- Componentes que no usan `label` ni `aria-describedby` devuelven `label` y `helper` vacíos. Lee esos textos de la captura.
- Si el script falla en la página, repórtalo y sigue con la captura. No lo reescribas en cada pantalla.
