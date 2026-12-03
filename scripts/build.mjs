// Builds every static asset used by README.md (npm run build).
import { C, text, measure, wrap, headline, pills, stars, horizon, svg, save, source, webp } from './lib.mjs';

/* ---------- Hero ---------- */
function hero(name, w, h, size, top) {
  const cx = w / 2, m = w < 500, y0 = m ? 92 : 104, lh = size * 1.22;
  const label = (s, y) => headline([['', s]], cx, y, size);
  const phrases = ['digital experiences', 'beautiful interfaces', 'seamless products'];
  const rot = phrases.map((p, i) => headline([['em', p]], cx, y0 + lh * 2 + size * 0.1, size * (m ? 1 : 1.06), { attrs: `class="p p${i}"` })).join('');
  const y = y0 + lh * 2 + size * (m ? 1.25 : 1.05), fs = m ? 12.5 : 14;
  const a = "Hello, I'm ", b = 'David', c = 'a Full Stack Developer', av = m ? 24 : 28, g = 8;
  const wa = measure('sans', a, fs) + 4, wb = measure('medium', b, fs), wc = measure('sans', c, fs);
  let x = cx - (wa + wb + g + av + g + wc) / 2;
  const hello = text('sans', a, x, y, fs, { fill: C.muted }) + text('medium', b, x + wa, y, fs)
    + `<clipPath id="av"><circle cx="${x + wa + wb + g + av / 2}" cy="${y - fs * 0.35}" r="${av / 2}"/></clipPath><image href="${webp('avatar')}" x="${x + wa + wb + g}" y="${y - fs * 0.35 - av / 2}" width="${av}" height="${av}" clip-path="url(#av)"/>`
    + text('sans', c, x + wa + wb + g + av + g, y, fs, { fill: C.muted });
  const css = `.p{opacity:0;animation:ph 12s ease-in-out infinite}.p0{opacity:1}.p1{animation-delay:4s}.p2{animation-delay:8s}.p0{animation-name:ph0}@keyframes ph{0%{opacity:0}5%,31%{opacity:1}36%,to{opacity:0}}@keyframes ph0{0%,31%{opacity:1}36%,95%{opacity:0}to{opacity:1}}`;
  save(name, svg(w, h, stars(m ? 70 : 130, w, top + 20) + horizon(w, h, top) + text('medium', 'DO', 24, 36, 15, { track: -0.5 })
    + text('mono', 'DEV-ID.DEV', w - 24, 35, 9.5, { anchor: 'end', track: 2.4, fill: C.muted })
    + label('I love turning', y0 + (m ? 0 : 8)) + label('ideas into', y0 + lh) + rot + hello,
  { title: 'David Oviedo, Full Stack Developer', css }));
}
hero('hero', 860, 440, 64, 366);
hero('hero-mobile', 380, 400, 39, 336);

/* ---------- Section headings: transparent, one per colour scheme ---------- */
const heads = {
  about: ['ABOUT', [['', "I'm David, a creative"], ['em', 'developer']]],
  projects: ['PROJECTS', [['', 'Selected'], ['em', 'Projects']]],
  stack: ['TECH STACK', [['', 'Tools I'], ['em', 'ship'], ['', 'with']]],
  gear: ['THE GEAR', [['', 'What powers'], ['em', 'my work']]],
  certs: ['CERTIFICATIONS', [['', 'Always'], ['em', 'learning']]],
};
for (const [k, [label, parts]] of Object.entries(heads)) {
  for (const mode of ['dark', 'light']) {
    const d = mode === 'dark';
    const body = text('mono', label, 190, 16, 10, { anchor: 'middle', track: 2.5, fill: d ? '#8b8b8b' : '#666' })
      + headline(parts, 190, 60, k === 'about' ? 27 : 36, { fill: d ? C.fg : '#0a0a0a', stops: d ? undefined : ['#0f7fb3', '#1e90c8', '#b86e00'] });
    save(`heading-${k}-${mode}`, svg(380, 78, body, { title: parts.map((p) => p[1]).join(' '), panel: false }));
  }
}

/* ---------- Buttons ---------- */
const icons = {
  arrow: '<path d="M3 8h10M9 4l4 4-4 4"/>',
  globe: '<circle cx="8" cy="8" r="6"/><path d="M2 8h12M8 2c4 4 4 8 0 12M8 2c-4 4-4 8 0 12"/>',
  linkedin: '<path d="M2.5 6.5v7M2.5 2.8v.1M6.5 13.500v-7M6.500 9.500c0-4 6.5-4 6.5 0v4"/>',
  instagram: '<rect x="2" y="2" width="12" height="12" rx="3.5"/><circle cx="8" cy="8" r="2.8"/><path d="M11.400 4.600v.01"/>',
};
for (const [name, label, ic, primary] of [['connect', "Let's Connect", 'arrow', 1], ['portfolio', 'dev-id.dev', 'globe'], ['linkedin', 'LinkedIn', 'linkedin'], ['instagram', 'Instagram', 'instagram']]) {
  const tw = measure('medium', label, 14), w = Math.ceil(tw + 62), h = 44;
  const ix = primary ? 22 + tw + 8 : 20, tx = primary ? 22 : 44;
  const body = `<rect x="1" y="1" width="${w - 2}" height="42" rx="21" fill="${primary ? '#000' : '#111'}" stroke="#fff" stroke-opacity=".16"/>`
    + (primary ? `<rect class="sh" x="1" y="1" width="${w - 2}" height="42" rx="21" fill="none" stroke="${C.accentLight}" stroke-width="1.5" stroke-linecap="round" pathLength="100" stroke-dasharray="16 84"/>` : '')
    + text('medium', label, tx, 27, 14, { fill: primary ? '#fff' : '#c4c4c4' })
    + `<g transform="translate(${ix} 14)" fill="none" stroke="${primary ? '#fff' : '#c4c4c4'}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">${icons[ic]}</g>`;
  save('button-' + name, svg(w, h, body, { title: label, panel: false, css: '.sh{animation:sh 5s linear infinite}@keyframes sh{to{stroke-dashoffset:-100}}' }));
}

/* ---------- Projects: the alternating timeline from the portfolio ---------- */
const projects = [
  ['designo', 'Designo Studio', 'Website', 'Q2 2026', 'Corporate website for a digital marketing agency in Valencia, in six languages and with content managed in Sanity CMS.', ['NEXT.JS', 'REACT', 'TYPESCRIPT', 'SANITY CMS', 'VERCEL'], 'designostudio.com', 840 / 1440],
  ['crm', 'CRM Designo', 'Web App', 'Q2 2026', 'Internal CRM that brings sales, clients, projects, tasks and invoicing together. Built with two other developers during my internship.', ['REACT NATIVE', 'EXPO', 'NESTJS', 'POSTGRESQL', 'DOCKER', 'GITHUB ACTIONS'], 'Private project', 800 / 1371],
  ['viniloteca', 'Viniloteca', 'Mobile App', 'Q1 2026', 'Mobile app for a vinyl rental shop: search records through the Discogs API and manage rentals of up to 15 days.', ['REACT NATIVE', 'EXPO', 'TYPESCRIPT', 'SUPABASE', 'ZUSTAND', 'REACT QUERY'], 'View on GitHub', 1384 / 1654],
  ['cuidemjunts', 'CuidemJunts', 'Web App', 'Q4 2025', 'Phone follow-up platform for elderly people at risk of loneliness, used by IES Pou Clar students with the residents of a care home in Ontinyent.', ['FLUTTER', 'DART', 'RIVERPOD', 'NESTJS', 'TYPEORM', 'POSTGRESQL', 'DOCKER'], 'View on GitHub', 1120 / 1920],
  ['nexusarena', 'NexusArena', 'ERP Module', 'Q1 2026', 'Odoo 18 module for running eSports tournaments end to end, from registrations and invoicing to brackets and standings.', ['ODOO 18', 'PYTHON', 'XML', 'POSTGRESQL', 'DOCKER'], 'View on GitHub', 1120 / 1920],
];
const dots = `<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="#fff" opacity=".09"/></pattern>`;
function shot(id, x, y, w, ratio) {
  if (id === 'viniloteca') return { out: `<image href="${webp(id)}" x="${x}" y="${y}" width="${w}" height="${w * ratio}"/>`, h: w * ratio };
  const bar = 18, h = bar + w * ratio;
  return { h, out: `<clipPath id="win"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="9"/></clipPath><g clip-path="url(#win)"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#262626"/>${[0, 1, 2].map((i) => `<circle cx="${x + 12 + i * 9}" cy="${y + 9}" r="2.5" fill="#555"/>`).join('')}<rect x="${x + w * 0.3}" y="${y + 5}" width="${w * 0.4}" height="8" rx="4" fill="#3a3a3a"/><image href="${webp(id)}" x="${x}" y="${y + bar}" width="${w}" height="${w * ratio}"/></g><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="9" fill="none" stroke="#fff" stroke-opacity=".14"/>` };
}
projects.forEach(([id, name, kind, when, desc, tags, cta, ratio], i) => {
  const num = `0${i + 1} — ${kind}`, title = `${name}: ${desc}`;
  const meta = (x, y, end) => {
    const nw = measure('mono', num, 10.5), qw = measure('mono', when, 9.5, 0.5) + 18, x0 = end ? x - nw - 10 - qw : x;
    return text('mono', num, x0, y, 10.5, { fill: C.muted }) + pills([when], x0 + nw + 10, y - 15, 200).out;
  };
  const link = (x, y, anchor) => text('medium', cta + (id === 'crm' ? '' : ' →'), x, y, 12.5, { fill: C.accentLight, anchor });
  { // desktop
    const W = 860, H = 296, textLeft = i % 2 === 0, tx = textLeft ? 396 : 464, al = textLeft ? 'end' : 'start';
    const iw = id === 'viniloteca' ? 300 : 362, ih = shot(id, 0, 0, iw, ratio).h;
    const ix = textLeft ? 464 + (362 - iw) / 2 : 34 + (362 - iw) / 2;
    const lines = wrap('sans', desc, 13.5, 352);
    const p = pills(tags, tx, 0, 352, { align: al });
    let y = Math.round((H - (22 + 42 + 18 + lines.length * 21 + 8 + p.height + 32)) / 2) + 14;
    let b = `<defs>${dots}<linearGradient id="ln" x1="0" x2="0" y1="0" y2="1"><stop stop-color="${C.accent}" stop-opacity="0"/><stop offset=".5" stop-color="${C.accent}" stop-opacity=".7"/><stop offset="1" stop-color="${C.accent}" stop-opacity="0"/></linearGradient></defs><rect width="${W}" height="${H}" fill="url(#dots)"/><rect x="429.5" width="1" height="${H}" fill="url(#ln)"/><circle class="br" cx="430" cy="${y - 4}" r="11" fill="${C.accent}" fill-opacity=".2"/><circle cx="430" cy="${y - 4}" r="5" fill="${C.bg}" stroke="${C.accent}" stroke-width="2"/>`;
    b += meta(tx, y, textLeft); y += 42;
    b += text('serif', name, tx, y, 31, { anchor: al }); y += 30;
    for (const l of lines) { b += text('sans', l, tx, y, 13.5, { fill: C.muted, anchor: al }); y += 21; }
    y -= 4; b += pills(tags, tx, y, 352, { align: al }).out; y += p.height + 25;
    b += link(tx, y, al) + shot(id, ix, (H - ih) / 2, iw, ratio).out;
    save('project-' + id, svg(W, H, b, { title }));
  }
  { // mobile
    const W = 380, iw = id === 'viniloteca' ? 250 : 340, s = shot(id, (W - iw) / 2, 20, iw, ratio);
    let y = 20 + s.h + 36, b = `<defs>${dots}</defs><rect width="${W}" height="700" fill="url(#dots)"/>` + s.out + meta(20, y); y += 42;
    b += text('serif', name, 20, y, 31); y += 30;
    for (const l of wrap('sans', desc, 14, 340)) { b += text('sans', l, 20, y, 14, { fill: C.muted }); y += 21.5; }
    const p = pills(tags, 20, y - 3, 340); b += p.out; y += p.height + 24;
    b += link(20, y, 'start');
    save('project-' + id + '-mobile', svg(W, Math.round(y + 22), b, { title }));
  }
});

/* ---------- Tech stack, with the portfolio's own icons ---------- */
const raw = JSON.parse(source('stack.json'));
const names = Object.keys(raw);
// Brand colours that disappear on black, lightened.
const COLOR = /color: ?(rgb\([^)]*\)|#[0-9a-f]+|[a-z]+)/i;
const LIFT = { 'NEXT.JS': [[COLOR, 'color:#fff']], MARIADB: [[COLOR, 'color:#4f9fb8']], MYSQL: [[COLOR, 'color:#6ba3cc']], POSTGRESQL: [[COLOR, 'color:#6a9bd8']], '.NET': [[COLOR, 'color:#8f74f0']] };
function stack(file, W, rowsOf) {
  const h = 38, gap = 10, rows = [[]]; let w = 0;
  for (const n of names) {
    const pw = measure('mono', n, 11.5, 0.4) + 48;
    if (w + pw > rowsOf && rows.at(-1).length) { rows.push([]); w = 0; }
    rows.at(-1).push([n, pw]); w += pw + gap;
  }
  const H = rows.length * (h + gap) - gap + 56; let b = '';
  rows.forEach((r, j) => {
    let x = W / 2 - r.reduce((a, [, pw]) => a + pw + gap, -gap) / 2; const y = 28 + j * (h + gap);
    for (const [n, pw] of r) {
      const ic = (LIFT[n] || []).reduce((s, [a, c]) => s.replace(a, c), raw[n]).replace(/<svg([^>]*)>/, (_, a) => `<svg${a.replace(/\s(width|height|class|x|y)="[^"]*"/g, '')} x="${(x + 14).toFixed(1)}" y="${y + 11}" width="16" height="16">`);
      b += `<rect x="${x.toFixed(1)}" y="${y}" width="${pw.toFixed(1)}" height="${h}" rx="19" fill="#fff" fill-opacity=".035" stroke="#fff" stroke-opacity=".11"/><g color="#fff">${ic}</g>` + text('mono', n, x + 38, y + 23, 11.5, { fill: '#c9c9c9', track: 0.4 });
      x += pw + gap;
    }
  });
  save(file, svg(W, H, b, { title: 'Tech stack: ' + names.join(', '), fill: C.card }));
}
stack('stack', 860, 790); stack('stack-mobile', 380, 346);

/* ---------- Homelab terminal ---------- */
const boot = ['Started Proxmox VE', 'Detected Intel i7-11700K · 32 GB RAM', 'NVIDIA GeForce RTX 3060 ready (GPU passthrough)', 'Mounted TrueNAS storage pool', 'Started Docker and Kubernetes apps', 'Started OpenWebUI + Ollama'];
for (const [file, W, fs] of [['homelab', 860, 13], ['homelab-mobile', 380, 10.2]]) {
  const x = W < 500 ? 18 : 32, lh = fs * 2; let y = 70, b = `<rect width="${W}" height="38" fill="#141414"/>${['#ff5f57', '#febc2e', '#28c840'].map((c, i) => `<circle cx="${20 + i * 16}" cy="19" r="5" fill="${c}"/>`).join('')}` + text('mono', 'root@proxmox — boot', W / 2, 23, 11, { anchor: 'middle', fill: C.dim });
  boot.forEach((l) => {
    const ow = measure('mono', '[ OK ] ', fs);
    b += text('mono', '[ OK ]', x, y, fs, { fill: '#28c840' }) + text('mono', l, x + ow, y, fs, { fill: '#c9c9c9' }); y += lh;
  });
  y += 4; const end = '> Reached target Homelab.';
  b += text('mono', end, x, y, fs, { fill: C.accentLight }) + `<rect class="cu" x="${x + measure('mono', end, fs) + 6}" y="${y - fs * 0.85}" width="${fs * 0.55}" height="${fs * 1.1}" fill="${C.accentLight}"/>`;
  save(file, svg(W, Math.round(y + 26), b, { title: 'Homelab boot log', fill: C.card, css: '.cu{animation:cu 1.2s steps(2,jump-none) infinite}@keyframes cu{to{opacity:0}}' }));
}

/* ---------- Certifications ---------- */
for (const [id, by, name, meta, iw, ih, cta] of [
  ['aws', 'AWS ACADEMY', 'Cloud Foundations', ['Nov 2025', '20 hours'], 104, 104, 'Verify on Credly'],
  ['bigschool', 'BIG SCHOOL', 'Desarrollo con IA: de 0 a Producción', ['Mar 2026', '6 hours'], 140, 108, 'View PDF'],
  ['udemy', 'UDEMY', 'Guía completa MongoDB: Aprende desde Cero hasta Experto', ['Feb 2026', '28.5 hours'], 140, 104, 'Verify credential'],
]) {
  const W = 276, H = 324; let y = 206;
  let b = `<rect width="${W}" height="150" fill="#101010"/><rect y="150" width="${W}" height="1" fill="#fff" opacity=".1"/><clipPath id="ci"><rect x="${(W - iw) / 2}" y="${75 - ih / 2}" width="${iw}" height="${ih}" rx="${id === 'aws' ? 0 : 6}"/></clipPath><image href="${webp('cert-' + id)}" x="${(W - iw) / 2}" y="${75 - ih / 2}" width="${iw}" height="${ih}" clip-path="url(#ci)"/>` + text('mono', by, 20, 180, 9.5, { track: 2.2, fill: C.dim });
  for (const l of wrap('medium', name, 15, 238)) { b += text('medium', l, 20, y, 15); y += 20; }
  b += pills(meta, 20, 262, 240).out + text('medium', cta + ' →', 20, 304, 12.5, { fill: C.accentLight });
  save('cert-' + id, svg(W, H, b, { title: `${name}, ${by}`, fill: C.card }));
}

/* ---------- Footer: perspective grid from the contact section ---------- */
for (const [file, W, H, size] of [['footer', 860, 270, 44], ['footer-mobile', 380, 270, 33]]) {
  const m = W < 500, hz = 60; let g = '';
  for (let i = -14; i <= 14; i++) g += `<path d="M${W / 2 + i * 16} ${hz}L${W / 2 + i * 120} ${H}"/>`;
  for (let i = 0; i < 9; i++) g += `<path d="M0 ${(hz + (H - hz) * (i / 9) ** 2).toFixed(1)}H${W}"/>`;
  const cx = W / 2;
  const b = `<linearGradient id="gf" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity=".2"/></linearGradient><mask id="gm"><rect width="${W}" height="${H}" fill="url(#gf)"/></mask><g mask="url(#gm)"><g stroke="${C.accent}" stroke-opacity=".2" fill="none">${g}</g></g>` + stars(40, W, H, 4)
    + text('mono', 'GET IN TOUCH', cx, 74, 10, { anchor: 'middle', track: 2.5, fill: C.dim })
    + (m ? headline([['', 'Ready to bring']], cx, 122, size) + headline([['', 'your'], ['em', 'vision'], ['', '?']], cx, 164, size) : headline([['', 'Ready to bring your'], ['em', 'vision'], ['', '?']], cx, 136, size))
    + text('sans', 'hello@dev-id.dev', cx, m ? 208 : 184, 15, { anchor: 'middle', fill: C.muted });
  save(file, svg(W, H, b, { title: 'Ready to bring your vision? hello@dev-id.dev' }));
}
