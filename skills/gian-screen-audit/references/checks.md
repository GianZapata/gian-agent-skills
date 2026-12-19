# Medición en la página

Un script para evaluar en el navegador (`browser_evaluate`, `page.evaluate` o equivalente). Devuelve **candidatos**, no hallazgos: cada uno se confirma en la captura antes de entrar al reporte. Corre después de la pasada visual (`SKILL.md`, paso 3), en cada viewport y en cada estado que importe (modal abierto incluido). Un candidato sobre su umbral nunca se ignora: termina en hallazgo o descartado con motivo (`SKILL.md`, paso 7).

```js
() => {
  const clipped = (el) => {
    for (let p = el; p && p !== document.documentElement; p = p.parentElement) {
      const r = p.getBoundingClientRect();
      const s = getComputedStyle(p);
      if (s.opacity === '0') return true;
      if ((r.width <= 1 || r.height <= 1) && s.overflow !== 'visible') return true;
    }
    return false;
  };
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !clipped(el);
  };
  const frameOf = (el) => {
    const h = el.getBoundingClientRect().height;
    let node = el;
    for (let i = 0; i < 4 && node; i++, node = node.parentElement) {
      if (parseFloat(getComputedStyle(node).borderLeftWidth) > 0 && node.getBoundingClientRect().height <= h + 16) return node;
    }
    return el;
  };
  const clean = (t) => (t || '').replace(/\s+/g, ' ').trim();
  const px = (v) => Math.round(parseFloat(v) || 0);
  const root = document.querySelector('[role="dialog"]') || document.querySelector('main') || document.body;
  const rootRect = root.getBoundingClientRect();

  // R4: ancho cubierto por contenido y contenedores contra el ancho útil.
  const contentRects = (el) => {
    const rects = [];
    const range = document.createRange();
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      if (!n.textContent.trim() || !n.parentElement || !visible(n.parentElement)) continue;
      range.selectNodeContents(n);
      rects.push(...range.getClientRects());
    }
    for (const m of el.querySelectorAll('svg, img, canvas, video, input, select, textarea, button')) {
      if (visible(m)) rects.push(m.getBoundingClientRect());
    }
    return rects.filter((b) => b.width > 0 && b.height > 0);
  };
  const framed = [...root.querySelectorAll('*')].filter((el) => {
    if (!visible(el)) return false;
    const s = getComputedStyle(el);
    return el.matches('table, [role="table"], [role="grid"]') || s.boxShadow !== 'none' || (parseFloat(s.borderLeftWidth) > 0 && parseFloat(s.borderRightWidth) > 0);
  }).map((el) => el.getBoundingClientRect());
  let covered = 0;
  let cursor = rootRect.left;
  const spans = [...contentRects(root), ...framed].sort((a, b) => a.left - b.left);
  for (const b of spans) {
    const start = Math.max(b.left, cursor);
    const end = Math.min(b.right, rootRect.right);
    if (end > start) { covered += end - start; cursor = end; }
  }
  const width = spans.length
    ? { usable: Math.round(rootRect.width), used: Math.round(covered), emptyRatio: +(1 - covered / rootRect.width).toFixed(2) }
    : { usable: Math.round(rootRect.width), used: 0, emptyRatio: null };

  // V5: marcador más ancho que el campo.
  const ruler = document.createElement('canvas').getContext('2d');
  const placeholderCut = (el, s) => {
    const text = el.getAttribute('placeholder');
    if (!text || el.value) return false;
    ruler.font = s.font || `${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;
    return ruler.measureText(text).width > el.clientWidth - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight);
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
        value: /pass/i.test([el.type, el.name, el.id, el.getAttribute('autocomplete')].join(' ')) ? '' : (el.value ?? ''),
        disabled: el.disabled || el.readOnly || el.getAttribute('aria-disabled') === 'true',
        height: Math.round(frameOf(el).getBoundingClientRect().height),
        radius: getComputedStyle(frameOf(el)).borderTopLeftRadius,
        padLeft: px(s.paddingLeft),
        padRight: px(s.paddingRight),
        textInset: (() => {
          const start = r.left + parseFloat(s.paddingLeft);
          const fr = frameOf(el).getBoundingClientRect();
          const prev = el.previousElementSibling;
          const pr = prev && visible(prev) ? prev.getBoundingClientRect() : null;
          const sameRow = pr && pr.top < r.bottom && pr.bottom > r.top && pr.right <= start + 1 && pr.right > fr.left;
          return Math.round(start - (sameRow ? pr.right : fr.left));
        })(),
        labelGap: lr ? Math.round(sameRow ? r.left - lr.right : r.top - lr.bottom) : null,
        labelSide: lr ? (sameRow ? 'inline' : 'above') : null,
        placeholderCut: placeholderCut(el, s),
      };
    });

  // V2: formas por tipo de control.
  const kind = (el) => el.matches('button, [role="button"]') ? 'button'
    : el.matches('input[type=checkbox], [role="checkbox"], [role="switch"]') ? 'checkbox'
    : el.matches('select, [role="combobox"]') ? 'select' : 'field';
  const shapeCount = new Map();
  for (const el of [...root.querySelectorAll('button, [role="button"], input:not([type=hidden]):not([type=radio]), select, textarea, [role="combobox"], [role="checkbox"], [role="switch"]')].filter(visible)) {
    if (kind(el) === 'button' && !clean(el.textContent)) continue;
    const box = kind(el) === 'field' ? frameOf(el) : el;
    const r = box.getBoundingClientRect();
    const radius = parseFloat(getComputedStyle(box).borderTopLeftRadius) || 0;
    const key = `${kind(el)}|${radius >= r.height / 2 ? 'pill' : radius}`;
    shapeCount.set(key, (shapeCount.get(key) || 0) + 1);
  }
  const shapes = [...shapeCount].map(([key, count]) => { const [type, radius] = key.split('|'); return { type, radius, count }; });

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
    shapes,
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
| `width.emptyRatio` | `null`: no hay contenido medible; se revisa como estado vacío, no como R4 | E |
| `controls[].placeholderCut` | `true` | V5 |
| `shapes[]` | dos filas del mismo `type` con distinto `radius` | R11 si `type` es `field` o `select`; V2 en los demás |
| `controls[].textInset` | menor a 8: el texto empieza a menos de 8 px del borde del campo o del divisor que lo precede | R11 |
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
  const clipped = (el) => {
    for (let p = el; p && p !== document.documentElement; p = p.parentElement) {
      const r = p.getBoundingClientRect();
      const s = getComputedStyle(p);
      if (s.opacity === '0') return true;
      if ((r.width <= 1 || r.height <= 1) && s.overflow !== 'visible') return true;
    }
    return false;
  };
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !clipped(el);
  };
  const px = (v) => parseFloat(v) || 0;
  const clean = (t) => (t || '').replace(/\s+/g, ' ').trim();
  const contentRects = (el) => {
    const rects = [];
    const range = document.createRange();
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      if (!n.textContent.trim() || !n.parentElement || !visible(n.parentElement)) continue;
      range.selectNodeContents(n);
      rects.push(...range.getClientRects());
    }
    for (const m of el.querySelectorAll('svg, img, canvas, video, input, select, textarea, button')) {
      if (visible(m)) rects.push(m.getBoundingClientRect());
    }
    return rects.filter((b) => b.width > 0 && b.height > 0);
  };
  const textWidth = (el) => {
    const rects = contentRects(el);
    return rects.length ? Math.max(...rects.map((b) => b.right)) - Math.min(...rects.map((b) => b.left)) : 0;
  };
  const largestGap = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    let cursor = r.top + px(s.paddingTop);
    let max = 0;
    for (const b of contentRects(el).sort((a, c) => a.top - c.top)) {
      max = Math.max(max, b.top - cursor);
      cursor = Math.max(cursor, b.bottom);
    }
    return Math.max(max, r.bottom - px(s.paddingBottom) - cursor);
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
      return { label: label(el), height: Math.round(r.height), emptyRatio: +(largestGap(el) / r.height).toFixed(2) };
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
    const headBg = head[0] ? [head[0], head[0].closest('tr,[role="row"]'), head[0].closest('thead')].filter(Boolean).map((n) => getComputedStyle(n).backgroundColor).find((c) => c !== 'rgba(0, 0, 0, 0)') : null;
    const cols = head.map((th, i) => {
      const cells = rows.map((row) => row.querySelectorAll('td,[role="cell"],[role="gridcell"]')[i]).filter(Boolean);
      const longest = Math.max(textWidth(th), ...cells.map((c) => textWidth(c)));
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
      tintedHead: !!headBg && headBg !== getComputedStyle(t).backgroundColor,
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
| `tables[].tintedHead` | `true` y en la captura el fondo de la cabecera pesa más que las filas | D5 |
| `tables[].cols[].ratio` | mayor a 2 con otra columna `truncated` | D6 |
| `tables[].spare` | mayor a 0.50: las columnas se reparten el ancho sin necesitarlo | D6 |

- Las tarjetas se detectan por borde o sombra. Si el proyecto usa fondos planos sin borde, el script no las ve: mide el vacío a ojo en la captura y anota `Fuente: captura`.
- `tied` busca campos de fecha (input de fecha, grupo con segmentos o con etiqueta de fecha o rango) junto a grupos de botones o pestañas. Si el campo solo aparece al elegir una opción (por ejemplo «Personalizado»), elígela antes de correr el script. Otros pares ligados (búsqueda y filtros, paginación y tamaño de página) se revisan en la captura.
- D4 y D7 no tienen medición: se deciden en la pasada visual y con el código o el contrato de datos para nombrar la fuente del dato.
- Una gráfica hecha con divs o un fondo con imagen cuenta como vacío en `density`; se confirma en la captura.
- `density` mide solo la caja con borde más interna: una tarjeta que contiene otra caja con borde (zona de carga, vista previa) no se mide; su vacío se ve en la captura.

## Medir elementos señalados

Para confirmar lo que la captura mostró entre elementos concretos (alineación, radios, color). Solo se cambia la lista `texts`.

```js
() => {
  const texts = ['<texto visible 1>', '<texto visible 2>'];
  const clean = (t) => (t || '').replace(/\s+/g, ' ').trim();
  const own = (el) => clean(el.matches('input, textarea') ? el.value || el.getAttribute('placeholder') : el.textContent);
  const all = [...document.querySelectorAll('body *')].filter((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; });
  return texts.map((text) => {
    const el = all.filter((e) => own(e).toLowerCase().includes(text.toLowerCase())).sort((a, b) => own(a).length - own(b).length)[0];
    if (!el) return { text, found: false };
    const box = el.closest('button, [role="button"], input, select, textarea') || el;
    const range = document.createRange();
    range.selectNodeContents(el);
    const r = el.matches('input, textarea') || !el.textContent.trim() ? el.getBoundingClientRect() : range.getBoundingClientRect();
    return { text, found: true, left: Math.round(r.left), right: Math.round(r.right), top: Math.round(r.top), bottom: Math.round(r.bottom), radius: getComputedStyle(box).borderTopLeftRadius, color: getComputedStyle(el).color };
  });
}
```

Dos elementos que deberían compartir borde o renglón y difieren de 2 a 12 px en `left`, `right`, `top` o `bottom` son V1.

## Límites del script

- `enumKey` da falsos positivos con cualquier texto en `snake_case`. Confírmalo en la captura.
- `repeated` no ve la repetición entre un valor y un texto que lo contiene («empresa» y «empresa.dominio.com»). Esa se busca a ojo en la captura.
- El contraste no se mide aquí. Usa la herramienta de accesibilidad del navegador si existe.
- Componentes que no usan `label` ni `aria-describedby` devuelven `label` y `helper` vacíos. Lee esos textos de la captura.
- Si el script falla en la página, repórtalo y sigue con la captura. No lo reescribas en cada pantalla.
- Una acción suelta en la orilla (un botón de página) resta vacío a `width`; R4 se confirma en la captura.
- El primer script mide `main` o el diálogo abierto. Un panel fuera de `main` (una mitad de marca, una barra lateral) no entra en `width`: se mide con «Medir elementos señalados» o se juzga en la captura con `Fuente: captura`.
