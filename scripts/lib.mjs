// Shared drawing helpers. Text is converted to vector paths because GitHub
// shows SVGs as images, where web fonts are not loaded.
import fs from 'node:fs';
import { createRequire } from 'node:module';
import opentype from 'opentype.js';

const require = createRequire(import.meta.url);
const load = (p) => {
  const b = fs.readFileSync(require.resolve(p));
  return opentype.parse(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength));
};
const F = '@fontsource/';
export const fonts = {
  light: load(F + 'geist-sans/files/geist-sans-latin-300-normal.woff'),
  sans: load(F + 'geist-sans/files/geist-sans-latin-400-normal.woff'),
  medium: load(F + 'geist-sans/files/geist-sans-latin-500-normal.woff'),
  mono: load(F + 'geist-mono/files/geist-mono-latin-400-normal.woff'),
  serif: load(F + 'playfair-display/files/playfair-display-latin-400-italic.woff'),
};

// Tokens taken from the dev-id.dev stylesheet.
export const C = {
  bg: '#050505', card: '#0c0c0c', fg: '#f5f5f5', muted: '#a1a1a1', dim: '#8a8a8a',
  accent: '#3ab0e0', accentLight: '#6fd3e9', accentLighter: '#bff0fb', warm: '#f59e0b',
};

export const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

function layout(font, str, size, track) {
  const f = fonts[font], k = size / f.unitsPerEm, glyphs = f.stringToGlyphs(str);
  let x = 0;
  const out = glyphs.map((g, i) => {
    const at = x;
    const kern = glyphs[i + 1] ? f.getKerningValue(g, glyphs[i + 1]) : 0;
    x += (g.advanceWidth + kern) * k + track;
    return [g, at];
  });
  return { out, width: x - track };
}
export const measure = (font, str, size, track = 0) => layout(font, str, size, track).width;

export function text(font, str, x, y, size, { fill = C.fg, anchor = 'start', track = 0, attrs = '' } = {}) {
  const { out, width } = layout(font, str, size, track);
  const x0 = anchor === 'middle' ? x - width / 2 : anchor === 'end' ? x - width : x;
  const d = out.map(([g, at]) => g.getPath(x0 + at, y, size).toPathData(2)).join('');
  return `<path fill="${fill}" ${attrs} d="${d}"/>`;
}

function greedy(font, str, size, max) {
  const lines = [''];
  for (const w of str.split(' ')) {
    const t = lines.at(-1) ? lines.at(-1) + ' ' + w : w;
    if (measure(font, t, size) > max && lines.at(-1)) lines.push(w);
    else lines[lines.length - 1] = t;
  }
  return lines;
}

// Narrow the box while the line count holds, so no line ends up with one word.
export function wrap(font, str, size, max) {
  const n = greedy(font, str, size, max).length;
  while (greedy(font, str, size, max - 4).length === n) max -= 4;
  return greedy(font, str, size, max);
}

// "plain <serif gradient> plain" headline, centred on cx.
let gid = 0;
export function headline(parts, cx, y, size, { fill = C.fg, stops = [C.accentLight, C.accentLighter, C.warm], attrs = '' } = {}) {
  const sp = size * 0.24;
  const items = parts.map(([kind, s]) => {
    const font = kind === 'em' ? 'serif' : 'light', track = kind === 'em' ? 0 : -size * 0.025;
    return { kind, s, font, track, w: measure(font, s, size, track) };
  });
  const gap = (i) => (i && !/^[?.!,]/.test(items[i].s) ? sp : i ? size * 0.04 : 0);
  let x = cx - items.reduce((a, it, i) => a + it.w + gap(i), 0) / 2, out = '';
  items.forEach((it, i) => {
    x += gap(i);
    let f = fill;
    if (it.kind === 'em') {
      const id = 'h' + gid++;
      out += `<linearGradient id="${id}" gradientUnits="userSpaceOnUse" x1="${x.toFixed(1)}" x2="${(x + it.w).toFixed(1)}" y1="0" y2="0"><stop stop-color="${stops[0]}"/><stop offset=".5" stop-color="${stops[1]}"/><stop offset="1" stop-color="${stops[2]}"/></linearGradient>`;
      f = `url(#${id})`;
    }
    out += text(it.font, it.s, x, y, size, { fill: f, track: it.track });
    x += it.w;
  });
  return `<g ${attrs}>${out}</g>`;
}

// Mono pills, wrapped into rows. Returns markup and the height used.
export function pills(list, x, y, max, { align = 'start', size = 9.5, h = 22, gap = 6 } = {}) {
  const rows = [[]];
  let w = 0;
  for (const s of list) {
    const pw = measure('mono', s, size, 0.5) + 18;
    if (w + pw > max && rows.at(-1).length) { rows.push([]); w = 0; }
    rows.at(-1).push([s, pw]);
    w += pw + gap;
  }
  let out = '';
  rows.forEach((r, j) => {
    const tw = r.reduce((a, [, pw]) => a + pw + gap, -gap), yy = y + j * (h + gap);
    let px = align === 'end' ? x - tw : align === 'middle' ? x - tw / 2 : x;
    for (const [s, pw] of r) {
      out += `<rect x="${px.toFixed(1)}" y="${yy}" width="${pw.toFixed(1)}" height="${h}" rx="${h / 2}" fill="#fff" fill-opacity=".04" stroke="#fff" stroke-opacity=".12"/>`;
      out += text('mono', s, px + 9, yy + h / 2 + size * 0.35, size, { fill: '#b5b5b5', track: 0.5 });
      px += pw + gap;
    }
  });
  return { out, height: rows.length * (h + gap) - gap };
}

export function rng(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function stars(n, w, h, seed = 7) {
  const r = rng(seed), tint = ['#fff', '#fff', C.accentLighter, C.accentLight, C.warm];
  let s = '';
  for (let i = 0; i < n; i++) {
    const a = (0.25 + r() * 0.6).toFixed(2);
    const tw = r() < 0.3 ? ` class="tw" style="animation-delay:-${(r() * 6).toFixed(1)}s"` : '';
    s += `<circle cx="${(r() * w).toFixed(1)}" cy="${(r() * h).toFixed(1)}" r="${(0.4 + r() * 0.8).toFixed(2)}" fill="${tint[Math.floor(r() * 5)]}" opacity="${a}"${tw}/>`;
  }
  return s;
}

// The planet horizon from the portfolio hero. `top` is the y of its highest point.
export function horizon(w, h, top, strength = 1) {
  const rx = w * 1.05, ry = rx * 0.36, cy = top + ry, cx = w / 2;
  return `<defs>
<radialGradient id="sky" cx=".5" cy="1" r="1" gradientTransform="matrix(1 0 0 .85 0 .15)"><stop stop-color="${C.accent}" stop-opacity="${0.42 * strength}"/><stop offset=".5" stop-color="#1a5a74" stop-opacity="${0.26 * strength}"/><stop offset="1" stop-color="#1a5a74" stop-opacity="0"/></radialGradient>
<linearGradient id="rim"><stop stop-color="${C.accentLighter}" stop-opacity=".15"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="${C.accentLighter}" stop-opacity=".15"/></linearGradient>
<linearGradient id="earth" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#04090c"/><stop offset=".12" stop-color="${C.bg}"/></linearGradient>
<filter id="b1" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="${(w * 0.024).toFixed(1)}"/></filter>
<filter id="b2" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="${(w * 0.007).toFixed(1)}"/></filter></defs>
<rect width="${w}" height="${h}" fill="url(#sky)"/>
<g class="br"><ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="none" stroke="#18aef5" stroke-width="${w * 0.05}" opacity="${0.6 * strength}" filter="url(#b1)"/>
<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="none" stroke="${C.accentLight}" stroke-width="${w * 0.01}" opacity="${0.75 * strength}" filter="url(#b2)"/></g>
<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="url(#earth)" stroke="url(#rim)" stroke-width="1.2"/>`;
}

export const CSS = `.tw{animation:tw 5s ease-in-out infinite}.br{animation:br 7s ease-in-out infinite}@keyframes tw{50%{opacity:.1}}@keyframes br{0%,to{opacity:.8}50%{opacity:1}}`;
const CALM = `@media (prefers-reduced-motion:reduce){*{animation:none!important}}`;

export function svg(w, h, body, { title, css = '', radius = 18, panel = true, fill = C.bg } = {}) {
  const inner = panel
    ? `<clipPath id="frame"><rect width="${w}" height="${h}" rx="${radius}"/></clipPath><g clip-path="url(#frame)"><rect width="${w}" height="${h}" fill="${fill}"/>${body}</g><rect x=".5" y=".5" width="${w - 1}" height="${h - 1}" rx="${radius - 0.5}" fill="none" stroke="#fff" stroke-opacity=".12"/>`
    : body;
  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" role="img"><title>${esc(title)}</title><style>${CSS}${css}${CALM}</style>${inner}</svg>\n`;
}

const OUT = new URL('../assets/readme/', import.meta.url);
export const save = (name, s) => { fs.mkdirSync(OUT, { recursive: true }); fs.writeFileSync(new URL(name + '.svg', OUT), s); };
export const source = (f) => fs.readFileSync(new URL('./source/' + f, import.meta.url));
export const webp = (f) => 'data:image/webp;base64,' + source(f + '.webp').toString('base64');
