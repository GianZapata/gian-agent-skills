# Medición en la página

Un script para evaluar en el navegador (`browser_evaluate`, `page.evaluate` o equivalente). Devuelve **candidatos**, no hallazgos: cada uno se confirma en la captura antes de entrar al reporte. Corre después de mirar la captura, en cada viewport y en cada estado que importe (modal abierto incluido).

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

## Límites del script

- `enumKey` da falsos positivos con cualquier texto en `snake_case`. Confírmalo en la captura.
- `repeated` no ve la repetición entre un valor y un texto que lo contiene («empresa» y «empresa.dominio.com»). Esa se busca a ojo en la captura.
- El contraste no se mide aquí. Usa la herramienta de accesibilidad del navegador si existe.
- Componentes que no usan `label` ni `aria-describedby` devuelven `label` y `helper` vacíos. Lee esos textos de la captura.
- Si el script falla en la página, repórtalo y sigue con la captura. No lo reescribas en cada pantalla.
