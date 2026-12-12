// Drawing and controls of the page. Two ways of drawing the same fields:
//   chart  - the weather chart: isobars (energy landscape), wind barbs (probability current), wash (probability)
//   wind   - the wind map: streaks carried by the current
// Two sources: one potential, simulated here (sim.js); the mean over the sampled potentials, recorded by sim_mag.py.
'use strict';

const PAPER = '#EDF1EE', INK = '#161514', BROWN = '#A8644A', SLATE = '#20252B', ROSE = '#E88AA6';
const GREEN = ['#C6DDBD', '#A9CDA1', '#88BA85', '#63A46A', '#3E8B50'];
const ROSEW = ['#F1D3D6', '#EBBAC3', '#E39DAF', '#D87B98', '#C4527A'];
const SERIF = '"Old Standard TT", "Old Standard", Georgia, serif', FAT = '"Abril Fatface", Georgia, serif';
const $ = (s) => document.querySelector(s);
const DPR = Math.min(window.devicePixelRatio || 1, 2);

function canvas(w, h) {
  const c = document.createElement('canvas'); c.width = Math.round(w * DPR); c.height = Math.round(h * DPR);
  c.style.width = w + 'px'; c.style.height = h + 'px';
  const x = c.getContext('2d'); x.setTransform(DPR, 0, 0, DPR, 0, 0); return [c, x];
}
function hex(c) { return [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16)]; }
function niceStep(range, n) {
  const raw = range / n, p = Math.pow(10, Math.floor(Math.log10(raw))), m = raw / p;
  return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p;
}

// ---------------------------------------------------------------- level lines (marching squares, chained)
function levelLines(d, nx, ny, level) {
  const pts = new Map(), adj = new Map();
  const P = (id, x, y) => { if (!pts.has(id)) pts.set(id, [x, y]); };
  const link = (a, b) => { (adj.get(a) || adj.set(a, []).get(a)).push(b); (adj.get(b) || adj.set(b, []).get(b)).push(a); };
  for (let b = 0; b < ny - 1; b++) for (let a = 0; a < nx - 1; a++) {
    const i = b * nx + a, v0 = d[i], v1 = d[i + 1], v2 = d[i + nx + 1], v3 = d[i + nx];
    const k = (v0 > level ? 1 : 0) | (v1 > level ? 2 : 0) | (v2 > level ? 4 : 0) | (v3 > level ? 8 : 0);
    if (k === 0 || k === 15) continue;
    const eb = 2 * i, er = 2 * (i + 1) + 1, et = 2 * (i + nx), el = 2 * i + 1;
    const fb = () => P(eb, a + (level - v0) / (v1 - v0), b), fr = () => P(er, a + 1, b + (level - v1) / (v2 - v1));
    const ft = () => P(et, a + (level - v3) / (v2 - v3), b + 1), fl = () => P(el, a, b + (level - v0) / (v3 - v0));
    const seg = (e, f, g, h) => { e(); f(); link(g, h); };
    switch (k) {
      case 1: case 14: seg(fb, fl, eb, el); break;
      case 2: case 13: seg(fb, fr, eb, er); break;
      case 4: case 11: seg(fr, ft, er, et); break;
      case 8: case 7: seg(ft, fl, et, el); break;
      case 3: case 12: seg(fl, fr, el, er); break;
      case 6: case 9: seg(fb, ft, eb, et); break;
      case 5: case 10: {
        const c = (v0 + v1 + v2 + v3) / 4 > level;
        if ((k === 5) === c) { seg(fb, fr, eb, er); seg(ft, fl, et, el); } else { seg(fb, fl, eb, el); seg(fr, ft, er, et); }
      }
    }
  }
  const lines = [], used = new Set();
  const walk = (start) => {
    const line = [pts.get(start)]; used.add(start); let cur = start;
    for (;;) { const nb = adj.get(cur); let nxt = -1; for (const q of nb) if (!used.has(q)) { nxt = q; break; }
      if (nxt < 0) { if (nb.length === 2 && nb.includes(start) && line.length > 2) line.push(pts.get(start)); break; }
      used.add(nxt); line.push(pts.get(nxt)); cur = nxt; }
    lines.push(line);
  };
  for (const [id, nb] of adj) if (nb.length === 1 && !used.has(id)) walk(id);
  for (const id of adj.keys()) if (!used.has(id)) walk(id);
  return lines;
}

function strokeLines(x, lines, X, Y) {
  x.beginPath();
  for (const l of lines) { x.moveTo(X(l[0][0]), Y(l[0][1])); for (let i = 1; i < l.length; i++) x.lineTo(X(l[i][0]), Y(l[i][1])); }
  x.stroke();
}

// a figure set into a line, turned along it
function labelLine(x, l, X, Y, text, font, ground, ink, minLen, frac) {
  let len = 0; const cum = [0];
  for (let i = 1; i < l.length; i++) { len += Math.hypot(X(l[i][0]) - X(l[i - 1][0]), Y(l[i][1]) - Y(l[i - 1][1])); cum.push(len); }
  if (len < minLen) return;
  let k = 1; while (k < l.length - 1 && cum[k] < frac * len) k++;
  const a = Math.max(0, k - 3), b = Math.min(l.length - 1, k + 3);
  let ang = Math.atan2(Y(l[b][1]) - Y(l[a][1]), X(l[b][0]) - X(l[a][0])); if (ang > Math.PI / 2) ang -= Math.PI; if (ang < -Math.PI / 2) ang += Math.PI;
  x.save(); x.translate(X(l[k][0]), Y(l[k][1])); x.rotate(ang); x.font = font; x.textAlign = 'center'; x.textBaseline = 'middle';
  const w = x.measureText(text).width + 6; x.fillStyle = ground; x.fillRect(-w / 2, -7, w, 14); x.fillStyle = ink; x.fillText(text, 0, 0.5); x.restore();
}

// ---------------------------------------------------------------- wind barb
function barb(x, px, py, ux, uy, n, len) {
  const dx = ux, dy = -uy, tx = px - len * dx, ty = py - len * dy, nx = dy, ny = -dx;   // (nx, ny): left of the flow on screen
  x.moveTo(px, py); x.lineTo(tx, ty);
  let full = n >> 1, half = n & 1, pos = half && !full ? 3.2 : 0;
  for (let q = 0; q < full + half; q++) {
    const f = q < full ? 6.2 : 3.2, bx = tx + pos * dx, by = ty + pos * dy;
    x.moveTo(bx, by); x.lineTo(bx + f * (0.87 * nx - 0.5 * dx), by + f * (0.87 * ny - 0.5 * dy)); pos += 3.2;
  }
}

function drawBarbs(x, G, sx, sy, floor, step) {
  const { nx, ny } = G, circles = [];
  x.strokeStyle = INK; x.lineWidth = 0.9; x.beginPath();
  for (let b = step >> 1; b < ny; b += step) for (let a = step >> 1; a < nx; a += step) {
    const i = b * nx + a, m = Math.hypot(sx[i], sy[i]); if (!(m > floor)) continue;
    const n = Math.min(12, Math.floor(2 * Math.log10(m / floor)) + 1);
    barb(x, G.X(a), G.Y(b), sx[i] / m, sy[i] / m, n, Math.max(9, 1.35 * G.cell)); circles.push(G.X(a), G.Y(b));
  }
  x.stroke(); x.fillStyle = PAPER; x.lineWidth = 0.8;
  for (let q = 0; q < circles.length; q += 2) { x.beginPath(); x.arc(circles[q], circles[q + 1], 1.9, 0, 6.2832); x.fill(); x.stroke(); }
}

// ---------------------------------------------------------------- wash: one square per site, one tone per decade
function Wash(nx, ny, tones, lo) {
  const c = document.createElement('canvas'); c.width = nx; c.height = ny; const x = c.getContext('2d'), img = x.createImageData(nx, ny);
  const rgb = tones.map(hex), pg = hex(PAPER);
  return { canvas: c, set(logrho) {     // logrho(i) -> log10 probability at array index i
    const D = img.data;
    for (let b = 0; b < ny; b++) for (let a = 0; a < nx; a++) {
      const k = Math.floor(logrho(b * nx + a)) - lo, col = k < 0 ? pg : rgb[Math.min(k, rgb.length - 1)], o = 4 * ((ny - 1 - b) * nx + a);
      D[o] = col[0]; D[o + 1] = col[1]; D[o + 2] = col[2]; D[o + 3] = 255;
    }
    x.putImageData(img, 0, 0);
  } };
}

// ---------------------------------------------------------------- wind map
function Wind(G, n, ground) {
  const [tc, tx] = canvas(G.W, G.H); tx.fillStyle = ground; tx.fillRect(0, 0, G.W, G.H);
  const px = new Float32Array(n), py = new Float32Array(n), age = new Int16Array(n);
  let strength = null;      // (x, y) -> 0..1, set by step(); a streak is born at a place with probability rising with the current there
  const spawn = (i) => {
    for (let q = 0; q < 8; q++) { px[i] = Math.random() * (G.nx - 1); py[i] = Math.random() * (G.ny - 1); if (!strength || Math.random() < 0.04 + Math.pow(strength(px[i], py[i]), 2.5)) break; }
    age[i] = Math.random() * 90 | 0; };
  for (let i = 0; i < n; i++) spawn(i);
  const fade = ground === SLATE ? 'rgba(32,37,43,0.075)' : 'rgba(237,241,238,0.09)', ink = ground === SLATE ? '241,238,230' : '22,21,20';
  return { canvas: tc, clear() { tx.fillStyle = ground; tx.fillRect(0, 0, G.W, G.H); },
    step(sx, sy, floor, decades, vmax) {
      const { nx, ny } = G; tx.fillStyle = fade; tx.fillRect(0, 0, G.W, G.H);
      const paths = [new Path2D(), new Path2D(), new Path2D(), new Path2D()];
      const at = (x, y) => {
        const a = Math.min(nx - 2, Math.max(0, Math.floor(x))), b = Math.min(ny - 2, Math.max(0, Math.floor(y))), fx = x - a, fy = y - b, i = b * nx + a;
        const u = (sx[i] * (1 - fx) + sx[i + 1] * fx) * (1 - fy) + (sx[i + nx] * (1 - fx) + sx[i + nx + 1] * fx) * fy;
        const v = (sy[i] * (1 - fx) + sy[i + 1] * fx) * (1 - fy) + (sy[i + nx] * (1 - fx) + sy[i + nx + 1] * fx) * fy;
        const m = Math.hypot(u, v); if (!(m > floor)) return [0, 0, 0];
        const s = Math.min(1, Math.log10(m / floor) / decades); return [u / m * s, v / m * s, s];
      };
      strength = (x, y) => at(x, y)[2];
      for (let i = 0; i < n; i++) {
        const x0 = px[i], y0 = py[i], d1 = at(x0, y0), d2 = at(x0 + 0.5 * vmax * d1[0], y0 + 0.5 * vmax * d1[1]);
        const x1 = x0 + vmax * d2[0], y1 = y0 + vmax * d2[1];
        if (d2[2] > 0.03) { const p = paths[Math.min(3, d2[2] * 4 | 0)]; p.moveTo(G.X(x0), G.Y(y0)); p.lineTo(G.X(x1), G.Y(y1)); }
        px[i] = x1; py[i] = y1;
        if (++age[i] > 90 || x1 < 0 || y1 < 0 || x1 > nx - 1 || y1 > ny - 1 || d2[2] <= 0.03 && Math.random() < 0.08) { spawn(i); age[i] = 0; }
      }
      tx.lineWidth = 1.05; tx.lineCap = 'round';
      for (let q = 0; q < 4; q++) { tx.strokeStyle = 'rgba(' + ink + ',' + (0.22 + 0.2 * q) + ')'; tx.stroke(paths[q]); }
    } };
}

function geometry(nx, ny, width) {
  const cell = Math.max(4, width / nx);
  return { nx, ny, cell, W: Math.round(nx * cell), H: Math.round(ny * cell), X: (a) => (a + 0.5) * cell, Y: (b) => (ny - 1 - b + 0.5) * cell };
}

function graticule(x, G, x0, y0) {        // a dot per site, a line every ten sites; (x0, y0): site coordinates of index (0, 0)
  x.fillStyle = BROWN;
  if (G.cell >= 6) for (let b = 0; b < G.ny; b++) for (let a = 0; a < G.nx; a++) x.fillRect(G.X(a) - 0.5, G.Y(b) - 0.5, 1, 1);
  x.strokeStyle = BROWN; x.lineWidth = 0.6; x.beginPath();
  for (let a = 0; a < G.nx; a++) if ((a + x0) % 10 === 0) { x.moveTo(G.X(a), 0); x.lineTo(G.X(a), G.H); }
  for (let b = 0; b < G.ny; b++) if ((b + y0) % 10 === 0) { x.moveTo(0, G.Y(b)); x.lineTo(G.W, G.Y(b)); }
  x.stroke();
}
function frame(x, G, col) { x.strokeStyle = col; x.lineWidth = 2.4; x.strokeRect(1.2, 1.2, G.W - 2.4, G.H - 2.4); }

function smoothLog(src, nx, ny) {          // 3 x 3 mean of a field, for its level lines
  const out = new Float32Array(nx * ny);
  for (let b = 0; b < ny; b++) for (let a = 0; a < nx; a++) {
    let s = 0, n = 0;
    for (let q = -1; q <= 1; q++) for (let p = -1; p <= 1; p++) { const A = a + p, B = b + q; if (A >= 0 && B >= 0 && A < nx && B < ny) { s += src[B * nx + A]; n++; } }
    out[b * nx + a] = s / n;
  }
  return out;
}

// ================================================================ I. weather: one potential, live
const PRESETS = {
  hall: { alpha: 1 / 16, sigma: 0.5, force: 0.05, kind: 'lll', x0: -38, y0: 0, kick: 0, filter: 100, stop: 520 },
  orbit: { alpha: 1 / 64, sigma: 0.2, force: 0, kind: 'lll', x0: -6, y0: 0, kick: 0.5, filter: 0, stop: 240 },
  coast: { alpha: 1 / 16, sigma: 0.3, force: 0, kind: 'gap', x0: -47, y0: 0, ewidth: 0.2, stop: 560 },
};
const live = { Lx: 97, Ly: 57, p: Object.assign({ sign: 1, seed: 1 }, PRESETS.hall), preset: 'hall', style: 'chart', playing: true, dt: 2, track: [] };

function liveBuild() {
  const host = $('#live'), width = host.clientWidth, G = geometry(live.Lx, live.Ly, width), p = live.p;
  live.G = G; live.sim = live.sim || new Sim(live.Lx, live.Ly); const sim = live.sim;
  sim.setup({ alpha: p.sign * p.alpha, sigma: p.sigma, force: p.force, seed: p.seed });
  const phi = Math.abs(sim.phi);
  sim.launch(Object.assign({}, p, { e0: -4 + 2 * phi - phi * phi / 4 }));
  live.track = [[0, sim.cx, sim.cy]]; live.stop = p.stop;
  if (!live.cv || live.cv[0].style.width !== G.W + 'px') { host.innerHTML = ''; live.cv = canvas(G.W, G.H); host.appendChild(live.cv[0]); live.cv[0].addEventListener('click', liveClick); }
  live.wash = Wash(G.nx, G.ny, GREEN, -5); live.wind = Wind(G, 3600, SLATE);
  // the chart's fixed layer: graticule, isobars, H and L
  const [oc, ox] = canvas(G.W, G.H); live.ov = oc;
  graticule(ox, G, -sim.Rx, -sim.Ry);
  const f = 3, U = sim.landscape(f), d = U.data; let lo = Infinity, hi = -Infinity;
  for (let i = 0; i < d.length; i++) { d[i] *= 100; if (d[i] < lo) lo = d[i]; if (d[i] > hi) hi = d[i]; }
  const step = Math.max(1, niceStep(hi - lo, p.force ? 14 : 7)), X = (a) => G.X(a / f), Y = (b) => G.Y(b / f);
  ox.strokeStyle = INK; ox.lineWidth = 1; ox.lineJoin = 'round'; let n = 0;
  for (let L = Math.ceil(lo / step) * step; L < hi; L += step, n++) {
    const lines = levelLines(d, U.nx, U.ny, L + 1e-9); strokeLines(ox, lines, X, Y);
    if (n % 2 === 0) lines.forEach((l, q) => labelLine(ox, l, X, Y, String(Math.round(L)).replace('-', '−'), '13px ' + FAT, PAPER, INK, 170, 0.3 + 0.4 * ((q * 0.618) % 1)));
  }
  const W = 9; ox.font = 'bold 15px ' + SERIF; ox.textAlign = 'center'; ox.textBaseline = 'middle'; ox.lineWidth = 2.2; ox.strokeStyle = INK; ox.fillStyle = PAPER;
  for (let b = W; b < U.ny - W; b += 1) for (let a = W; a < U.nx - W; a += 1) {       // H and L at the extrema of the landscape
    if (a % f || b % f) continue; const v = d[b * U.nx + a]; let mx = true, mn = true;
    for (let q = -W * f; q <= W * f && (mx || mn); q += f) for (let pp = -W * f; pp <= W * f; pp += f) {
      const A = a + pp, B = b + q; if (A < 0 || B < 0 || A >= U.nx || B >= U.ny || (!pp && !q)) continue; const u = d[B * U.nx + A]; if (u >= v) mx = false; if (u <= v) mn = false; }
    if (mx || mn) { ox.strokeText(mx ? 'H' : 'L', X(a), Y(b)); ox.fillText(mx ? 'H' : 'L', X(a), Y(b)); }
  }
  frame(ox, G, INK);
  liveDraw(); liveLabels();
}

function liveDraw() {
  const { sim, G } = live, x = live.cv[1];
  if (live.style === 'chart') {
    live.wash.set((i) => Math.log10(sim.rho[i] + 1e-30)); x.imageSmoothingEnabled = false; x.drawImage(live.wash.canvas, 0, 0, G.W, G.H);
    x.drawImage(live.ov, 0, 0, G.W, G.H); drawBarbs(x, G, sim.sx, sim.sy, 1e-5, 3);
  } else {
    live.wind.step(sim.sx, sim.sy, 1e-5, 3, 0.4); x.drawImage(live.wind.canvas, 0, 0, G.W, G.H);
    const lg = new Float32Array(sim.N); for (let i = 0; i < sim.N; i++) lg[i] = Math.log10(sim.rho[i] + 1e-30);
    const sm = smoothLog(smoothLog(lg, G.nx, G.ny), G.nx, G.ny); x.strokeStyle = '#8FCB8B'; x.lineWidth = 0.9;
    for (let L = -4; L < 0; L++) strokeLines(x, levelLines(sm, G.nx, G.ny, L), G.X, G.Y);
    frame(x, G, INK);
  }
  // track of the centre, marked every 100 units of time
  const col = live.style === 'chart' ? INK : '#F1EEE6', bg = live.style === 'chart' ? PAPER : SLATE, T = live.p.kind === 'gap' ? [] : live.track;
  x.strokeStyle = col; x.lineWidth = 2; x.lineJoin = 'round'; x.beginPath();
  T.forEach((q, i) => { const X = G.X(q[1] + sim.Rx), Y = G.Y(q[2] + sim.Ry); i ? x.lineTo(X, Y) : x.moveTo(X, Y); }); x.stroke();
  x.font = 'italic 13px ' + SERIF; x.textAlign = 'center'; x.textBaseline = 'bottom';
  let next = 0;
  for (const q of T) if (q[0] >= next) { const X = G.X(q[1] + sim.Rx), Y = G.Y(q[2] + sim.Ry);
    x.fillStyle = bg; x.strokeStyle = col; x.lineWidth = 1.5; x.beginPath(); x.arc(X, Y, 4, 0, 6.2832); x.fill(); x.stroke();
    x.lineWidth = 3; x.strokeStyle = bg; x.strokeText(String(next), X, Y - 7); x.fillStyle = col; x.fillText(String(next), X, Y - 7); next += 100; }
  $('#live-time').textContent = 'time ' + Math.round(sim.t) + ' / J';
}

function liveLabels() {
  const p = live.p, sim = live.sim;
  $('#live-note').textContent = 'potential no. ' + p.seed + '  ·  flux ' + (p.sign < 0 ? '−' : '') + '1/' + Math.round(1 / p.alpha) + ' per plaquette  ·  disorder ' + p.sigma.toFixed(2) + ' J  ·  force ' + p.force.toFixed(3) + ' J per site  ·  open patch ' + live.Lx + ' × ' + live.Ly +
    (p.force ? '  ·  with no disorder the packet would drift ' + (p.force / Math.abs(sim.phi)).toFixed(3) + ' sites per unit time' : '');
  document.querySelectorAll('[data-preset]').forEach((b) => b.classList.toggle('on', b.dataset.preset === live.preset));
  document.querySelectorAll('[data-live-style]').forEach((b) => b.classList.toggle('on', b.dataset.liveStyle === live.style));
  $('#flux').value = String(Math.round(1 / p.alpha)); $('#sigma').value = p.sigma; $('#force').value = p.force;
  $('#sigma-v').textContent = p.sigma.toFixed(2) + ' J'; $('#force-v').textContent = p.force.toFixed(3) + ' J per site';
  $('#sign').textContent = p.sign > 0 ? 'out of the page' : 'into the page'; $('#play').textContent = live.playing ? 'pause' : 'run';
}

function liveClick(e) {
  const r = live.cv[0].getBoundingClientRect(), G = live.G, sim = live.sim;
  let x = Math.round((e.clientX - r.left) / G.cell - 0.5 - sim.Rx), y = Math.round(sim.Ry - ((e.clientY - r.top) / G.cell - 0.5));
  if (live.p.kind === 'gap') {            // to the nearest wall
    const d = [x + sim.Rx, sim.Rx - x, y + sim.Ry, sim.Ry - y], k = d.indexOf(Math.min(...d));
    if (k === 0) x = -sim.Rx + 1; else if (k === 1) x = sim.Rx - 1; else if (k === 2) y = -sim.Ry + 1; else y = sim.Ry - 1;
  } else { x = Math.max(-sim.Rx + 6, Math.min(sim.Rx - 6, x)); y = Math.max(-sim.Ry + 6, Math.min(sim.Ry - 6, y)); }
  live.p.x0 = x; live.p.y0 = y; liveBuild();
}

// ================================================================ II. climate: the mean, recorded
const SCENES = {
  hall: { title: 'Hall drift', lo: -5, floorA: 1e-5, floorC: 1e-7, dec: 4, step: 3, n: 3600,
    note: 'A packet of the lowest Landau level, pushed up the page. The average goes across, and round the packet the current circulates.' },
  hallm: { title: 'Field reversed', lo: -5, floorA: 1e-5, floorC: 1e-7, dec: 4, step: 3, n: 3600,
    note: 'The same push and the same strength of disorder, the field turned over. The average goes the other way, and the circulation turns the other way.' },
  orbit: { title: 'Orbit', lo: -4, floorA: 1e-4, floorC: 1e-6, dec: 4, step: 2, n: 3000,
    note: 'A kick and no push. The packet goes round; disorder winds the circle down; the average current keeps going round after the packet has come to rest.' },
  coast: { title: 'Coast', lo: -5, floorA: 1e-5, floorC: 1e-6, dec: 3.3, step: 3, n: 4200,
    note: 'Launched at the wall of the patch, between the two lowest Landau levels. The flow is one-way: it goes round the whole patch and does not turn back.' },
};
const clim = { scene: 'hall', style: 'wind', k: 0, playing: true, tick: 0 };

async function loadData() {
  const meta = JSON.parse($('#meta').textContent), b64 = $('#blob').textContent.trim();
  const bin = Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));
  const buf = await new Response(new Blob([bin]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const all = new Uint8Array(buf);
  for (const m of meta) Object.assign(SCENES[m.name], m, { bytes: all.subarray(m.offset, m.offset + m.frames * 3 * m.nx * m.ny) });
}

function climBuild() {
  const S = SCENES[clim.scene], host = $('#clim'), width = Math.min(host.clientWidth, S.nx < 90 ? 760 : 1e4), G = geometry(S.nx, S.ny, width);
  clim.G = G; host.innerHTML = ''; clim.cv = canvas(G.W, G.H); host.appendChild(clim.cv[0]);
  clim.wash = Wash(G.nx, G.ny, ROSEW, S.lo); clim.wind = Wind(G, S.n, SLATE);
  const [oc, ox] = canvas(G.W, G.H); clim.ov = oc; graticule(ox, G, S.x0, S.y0); frame(ox, G, INK);
  const n = S.nx * S.ny; clim.lg = new Float32Array(n); clim.sx = new Float32Array(n); clim.sy = new Float32Array(n);
  $('#scrub').max = S.frames - 1; clim.k = Math.min(clim.k, S.frames - 1); clim.have = -1;
  document.querySelectorAll('[data-scene]').forEach((b) => b.classList.toggle('on', b.dataset.scene === clim.scene));
  document.querySelectorAll('[data-clim-style]').forEach((b) => b.classList.toggle('on', b.dataset.climStyle === clim.style));
  $('#clim-note').textContent = S.note;
  $('#clim-foot').textContent = 'average over ' + S.samples.toLocaleString('en') + ' potentials  ·  probability to about ' + S.relp + ' per cent  ·  ' + S.res + ' per cent of the currents above the floor resolved  ·  flux ' + S.flux + ' per plaquette  ·  disorder ' + S.sigma + ' J  ·  force ' + S.force + ' J per site  ·  computed on an open patch ' + S.L + ' × ' + S.L + (S.nx < S.L || S.ny < S.L ? ', of which ' + S.nx + ' × ' + S.ny + ' sites are shown' : '');
  climDraw();
}

function climField() {
  const S = SCENES[clim.scene], n = S.nx * S.ny, o = clim.k * 3 * n, B = S.bytes; if (clim.have === clim.k) return; clim.have = clim.k;
  for (let i = 0; i < n; i++) {
    clim.lg[i] = B[o + i] / 28 - 8; const q = B[o + n + i], m = q ? Math.pow(10, q / 25 - 10) : 0, a = B[o + 2 * n + i] * (Math.PI / 128);
    clim.sx[i] = m * Math.cos(a); clim.sy[i] = m * Math.sin(a);
  }
  clim.sm = smoothLog(clim.lg, S.nx, S.ny);
}

function climDraw() {
  const S = SCENES[clim.scene], G = clim.G, x = clim.cv[1]; if (!S.bytes) return; climField();
  if (clim.style === 'wind') {
    clim.wind.step(clim.sx, clim.sy, S.floorC, S.dec, 0.4); x.drawImage(clim.wind.canvas, 0, 0, G.W, G.H);
    x.strokeStyle = ROSE; x.lineWidth = 0.9; for (let L = S.lo; L < 0; L++) strokeLines(x, levelLines(clim.sm, G.nx, G.ny, L), G.X, G.Y);
    frame(x, G, INK);
  } else {
    clim.wash.set((i) => clim.lg[i]); x.imageSmoothingEnabled = false; x.drawImage(clim.wash.canvas, 0, 0, G.W, G.H); x.drawImage(clim.ov, 0, 0, G.W, G.H);
    x.strokeStyle = INK; x.lineWidth = 1;
    for (let L = S.lo; L < 0; L++) { const lines = levelLines(clim.sm, G.nx, G.ny, L); strokeLines(x, lines, G.X, G.Y);
      lines.forEach((l) => labelLine(x, l, G.X, G.Y, '10' + '⁻' + '⁰¹²³⁴⁵⁶'[-L], 'bold 13px ' + SERIF, PAPER, INK, 220, 0.35)); }
    drawBarbs(x, G, clim.sx, clim.sy, S.floorA, S.step);
  }
  $('#clim-time').textContent = 'time ' + Math.round(S.times[clim.k]) + ' / J'; $('#scrub').value = clim.k; $('#cplay').textContent = clim.playing ? 'pause' : 'run';
}

// ================================================================ controls and loop
function wire() {
  document.querySelectorAll('[data-preset]').forEach((b) => b.addEventListener('click', () => { live.preset = b.dataset.preset; Object.assign(live.p, PRESETS[live.preset]); live.playing = true; liveBuild(); }));
  document.querySelectorAll('[data-live-style]').forEach((b) => b.addEventListener('click', () => { live.style = b.dataset.liveStyle; live.wind.clear(); liveLabels(); liveDraw(); }));
  $('#flux').addEventListener('change', (e) => { live.p.alpha = 1 / Number(e.target.value); liveBuild(); });
  $('#sign').addEventListener('click', () => { live.p.sign *= -1; live.p.x0 = -live.p.x0; liveBuild(); });     // the mirror image: launch from the other side
  $('#sigma').addEventListener('input', (e) => { live.p.sigma = Number(e.target.value); $('#sigma-v').textContent = live.p.sigma.toFixed(2) + ' J'; });
  $('#sigma').addEventListener('change', () => liveBuild());
  $('#force').addEventListener('input', (e) => { live.p.force = Number(e.target.value); $('#force-v').textContent = live.p.force.toFixed(3) + ' J per site'; });
  $('#force').addEventListener('change', () => liveBuild());
  $('#newpot').addEventListener('click', () => { live.p.seed++; liveBuild(); });
  $('#relaunch').addEventListener('click', () => liveBuild());
  $('#play').addEventListener('click', () => { live.playing = !live.playing; liveLabels(); });
  $('#speed').addEventListener('change', (e) => { live.dt = Number(e.target.value); });
  document.querySelectorAll('[data-scene]').forEach((b) => b.addEventListener('click', () => { clim.scene = b.dataset.scene; clim.k = 0; clim.playing = true; climBuild(); }));
  document.querySelectorAll('[data-clim-style]').forEach((b) => b.addEventListener('click', () => { clim.style = b.dataset.climStyle; climBuild(); }));
  $('#scrub').addEventListener('input', (e) => { clim.k = Number(e.target.value); clim.playing = false; climDraw(); });
  $('#cplay').addEventListener('click', () => { clim.playing = !clim.playing; climDraw(); });
  let rt = 0; window.addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { live.cv = null; liveBuild(); climBuild(); }, 200); });
}

function loop() {
  if (live.playing) {
    const sim = live.sim; sim.step(live.dt); live.track.push([sim.t, sim.cx, sim.cy]); liveDraw();
    if (sim.t >= live.stop) { live.playing = false; live.stop = Infinity; liveLabels(); }      // rest at the end of the run; 'run' carries on
  } else if (live.style === 'wind') liveDraw();
  const S = SCENES[clim.scene];
  if (S.bytes) {
    if (clim.playing && ++clim.tick % 5 === 0) clim.k = (clim.k + 1) % S.frames;
    if (clim.playing || clim.style === 'wind') climDraw();
  }
  requestAnimationFrame(loop);
}

async function main() {
  if (window.self === window.top) document.documentElement.style.background = PAPER;
  try { await document.fonts.ready; } catch (e) { /* fonts are a refinement */ }
  // a link can name a state: #preset=orbit&style=wind&t=150&scene=coast&cstyle=chart&k=40&hold
  const h = new URLSearchParams(window.__state || location.hash.slice(1));
  if (h.get('preset') in PRESETS) { live.preset = h.get('preset'); Object.assign(live.p, PRESETS[live.preset]); }
  if (h.get('style') === 'wind' || h.get('style') === 'chart') live.style = h.get('style');
  if (h.get('scene') in SCENES) clim.scene = h.get('scene');
  if (h.get('cstyle') === 'wind' || h.get('cstyle') === 'chart') clim.style = h.get('cstyle');
  if (h.has('sign')) { live.p.sign = -1; live.p.x0 = -live.p.x0; }
  wire(); liveBuild();
  if (h.has('t')) { const sim = live.sim, T = Math.min(2000, Number(h.get('t')) || 0); while (sim.t < T) { sim.step(2); live.track.push([sim.t, sim.cx, sim.cy]); } liveDraw(); }
  if (h.has('hold')) { live.playing = false; clim.playing = false; liveLabels(); }
  if (h.has('k')) clim.k = Number(h.get('k')) || 0;
  try { await loadData(); climBuild(); } catch (e) { $('#clim-note').textContent = 'The recorded runs could not be read in this browser (' + e.message + ').'; }
  requestAnimationFrame(loop);
}
main();
