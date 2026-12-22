(async function () {
  'use strict';
  const $ = s => document.querySelector(s), el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
  const app = $('#app'), canvas = $('#gl'), calm = matchMedia('(prefers-reduced-motion: reduce)');
  const store = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch { } } };

  // ---------- load
  const fail = t => { $('#load p').textContent = 'The model could not load'; $('#loadNote').textContent = t; $('#bar').hidden = true; };
  let A, model, bin;
  try {
    const json = f => fetch(f).then(r => { if (!r.ok) throw new Error(f); return r.json(); });
    [A, model] = await Promise.all([json('anatomy.json'), json('model.json')]);
    const r = await fetch('model-data.json'); if (!r.ok) throw new Error('model-data.json');
    const size = Math.ceil(model.bytes / 3) * 4 + 2, text = new Uint8Array(size); let n = 0;
    if (r.body && r.body.getReader) {
      const rd = r.body.getReader();
      for (;;) { const { done, value } = await rd.read(); if (done) break; text.set(value, n); n += value.length; $('#bar i').style.transform = `scaleX(${n / size})`; }
    } else { const a = new Uint8Array(await r.arrayBuffer()); text.set(a); n = a.length; }
    if (n !== size) throw new Error('incomplete');
    const code = new Uint8Array(128), out = new Uint8Array(model.bytes); [...'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'].forEach((c, i) => { code[c.charCodeAt(0)] = i; });
    for (let i = 1, o = 0; i < size - 1; i += 4) { const v = code[text[i]] << 18 | code[text[i + 1]] << 12 | code[text[i + 2]] << 6 | code[text[i + 3]]; out[o++] = v >> 16; if (o < out.length) out[o++] = v >> 8; if (o < out.length) out[o++] = v; }
    bin = out.buffer;
  } catch (e) { return fail('Check your connection, then open the page again.'); }
  let R; try { R = new HandGL(canvas); R.load(bin, model.meshes); } catch (e) { return fail('This browser can\u2019t draw 3D. On iPhone, update to iOS 15 or later.'); }
  const rig = model.rig, meshes = model.meshes;

  // ---------- parts
  const KIND = { bone: 0, ligament: 1, tendon: 2, muscle: 3, band: 4, spot: 5, sleeve: 6, skin: 7 };
  const LAYER = Object.fromEntries(A.layers.map(l => [l.id, l])), PART = Object.fromEntries(A.parts.map(p => [p.id, p])), MOVE = Object.fromEntries(A.moves.map(m => [m.id, m]));
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255);
  A.parts.forEach((p, i) => { p.where = new Set([p.region]); p.meshes = []; p.shade = ((i * 7) % 5 - 2) * .035; });
  for (const m of meshes) {
    const spot = m.id.includes(':'), pid = spot ? m.id.split(':')[0] : m.id.replace(/-t$/, '');
    m.part = PART[pid] || PART[m.id]; m.spot = spot ? m.id.split(':')[1][0] : null; m.part.meshes.push(m);
    if (!spot && (m.layer === 'tendon' || m.layer === 'muscle') && m.lo[1] < -1.5 && m.hi[1] > .8) m.part.where.add('wrist');
    const c = rgb(spot ? (m.spot === 'o' ? '#ff8f6b' : '#7fd6ff') : LAYER[m.layer].color), k = 1 + (m.layer === 'tendon' || m.layer === 'skin' ? 0 : m.part.shade);
    m.col = c.map((x, i) => Math.min(1, x * (k + (m.layer === 'muscle' ? [0, .6, .5][i] * m.part.shade * 3 : 0))));
  }
  const layersOf = p => p.layer === 'muscle' ? ['muscle', 'tendon'].filter(l => p.meshes.some(m => m.layer === l)) : [p.layer];
  const FINGER = { t: 'thumb', 2: 'pointer finger', 3: 'middle finger', 4: 'ring finger', 5: 'little finger' };
  const branchOf = b => { const n = rig.bones[b] || ''; return n === 'mc1' || n[0] === 't' && n !== 'triquetrum' ? FINGER.t : n[0] === 'f' ? FINGER[n[1]] : n === 'mc4' ? FINGER[4] : n === 'mc5' ? FINGER[5] : ''; };

  // ---------- state
  const ALL = ['bone', 'ligament', 'tendon', 'muscle', 'band', 'sleeve', 'skin'];
  const PRESETS = [['Everything', ALL], ['Muscles + tendons', ['tendon', 'muscle']], ['Bones + ligaments', ['bone', 'ligament']], ['Ligaments + tendons', ['ligament', 'tendon']], ['Bones only', ['bone']], ['Bones + tendons', ['bone', 'tendon', 'band']]];
  const fresh = () => ({ mode: 'explore', layers: [...ALL], hidden: [], region: 'all', side: 'all', solo: null, sel: null, branch: '', move: 'flex', t: 0, names: false });
  let S = Object.assign(fresh(), (window.claude && window.claude.hot && window.claude.hot.data) || {});
  try { window.claude && window.claude.hot && window.claude.hot.snapshot && window.claude.hot.snapshot(() => S); } catch { }

  function shown(p, layer) {
    if (S.solo) return S.solo === p.id;
    if (!S.layers.includes(layer) || S.hidden.includes(p.id)) return false;
    if (p.layer === 'skin') return true;
    if (S.region !== 'all' && !p.where.has(S.region)) return false;
    if (S.side !== 'all' && p.layer !== 'bone' && !(p.side === S.side || p.side === 'side' && S.side !== 'deep')) return false;
    return true;
  }
  const team = m => { const k = m || S.move, by = f => A.parts.filter(p => (p[f] || []).includes(k)); return { main: by('moves'), help: by('assist'), stop: by('brakes') }; };

  // ---------- camera
  const VIEWS = { palm: [0, 0], back: [Math.PI, 0], thumb: [Math.PI / 2, 0], little: [-Math.PI / 2, 0] };
  const HOME = { yaw: .22, pitch: .06, x: 0, y: 4.2, z: .1, size: 25 };
  const cam = { ...HOME }, goal = { ...HOME }; let fly = null, spin = [0, 0];
  const FOV = 24 * Math.PI / 180, view = new Float32Array(16), proj = new Float32Array(16);
  let W = 1, H = 1, box = { l: 0, r: 0, t: 0, b: 0 }, dirty = true, dist = 50;
  const wide = () => matchMedia('(min-width:700px),(orientation:landscape) and (max-height:500px)').matches;
  function freeBox() {
    const open = ['info', 'find', 'about'].map(i => $('#' + i)).find(e => !e.hidden) || $('#dock'), r = open.getBoundingClientRect();
    if (wide()) return { l: 0, t: 54, w: W - r.width, h: H - 64 };
    const top = 54; return { l: 0, t: top, w: W, h: Math.max(140, (open.classList.contains('tall') ? H * .5 : r.top) - top) };
  }
  let fb = null;
  function matrices() {
    const f = freeBox(); if (!fb || calm.matches) fb = { ...f }; else for (const k in f) { const d = f[k] - fb[k]; fb[k] += Math.abs(d) < .5 ? d : d * .22; if (Math.abs(d) > .5) dirty = true; }
    const cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
    // size = centimetres that fit in the free area (height, or 0.62 of it across)
    const per = Math.max(cam.size / fb.h, cam.size * .5 / fb.w), full = per * H; dist = full / 2 / Math.tan(FOV / 2);
    const r = [cy, 0, -sy], u = [-sy * sp, cp, -cy * sp], b = [sy * cp, sp, cy * cp], e = [cam.x, cam.y, cam.z];
    for (let i = 0; i < 3; i++) { view[i * 4] = r[i]; view[i * 4 + 1] = u[i]; view[i * 4 + 2] = b[i]; view[i * 4 + 3] = 0; }
    const d = v => v[0] * e[0] + v[1] * e[1] + v[2] * e[2]; view[12] = -d(r); view[13] = -d(u); view[14] = -d(b) - dist; view[15] = 1;
    const n = Math.max(.5, dist - 30), fz = dist + 30, k = 1 / Math.tan(FOV / 2); proj.fill(0);
    proj[0] = k * H / W; proj[5] = k; proj[10] = (fz + n) / (n - fz); proj[11] = -1; proj[14] = 2 * fz * n / (n - fz);
    proj[8] = -((fb.l + fb.w / 2) * 2 / W - 1); proj[9] = -(1 - (fb.t + fb.h / 2) * 2 / H);
    return per;
  }
  function project(p) {
    const v = [0, 1, 2].map(i => view[i] * p[0] + view[4 + i] * p[1] + view[8 + i] * p[2] + view[12 + i]), w = -v[2];
    return [((proj[0] * v[0] + proj[8] * v[2]) / w + 1) * W / 2, (1 - (proj[5] * v[1] + proj[9] * v[2]) / w) * H / 2];
  }
  function flyTo(to, ms = 550) {
    spin = [0, 0]; const from = { ...cam }, end = { ...cam, ...to };
    let dy = (end.yaw - from.yaw) % (2 * Math.PI); if (dy > Math.PI) dy -= 2 * Math.PI; if (dy < -Math.PI) dy += 2 * Math.PI; end.yaw = from.yaw + dy;
    if (calm.matches) { Object.assign(cam, end); fly = null; } else fly = { from, end, t0: performance.now(), ms };
    markView(end); wake();
  }
  function markView(c) { for (const b of $('#views').children) { const v = VIEWS[b.dataset.view], d = Math.cos(c.yaw - v[0]) * Math.cos(c.pitch); b.setAttribute('aria-pressed', d > .93); } }
  function bounds(ps) {
    let lo = [99, 99, 99], hi = [-99, -99, -99], pose = R.bones;
    for (const p of ps) for (const m of p.meshes) { if (m.spot) continue; for (let i = 0; i < 3; i++) { lo[i] = Math.min(lo[i], m.lo[i]); hi[i] = Math.max(hi[i], m.hi[i]); } }
    return { c: lo.map((x, i) => (x + hi[i]) / 2), s: Math.hypot(...hi.map((x, i) => x - lo[i])) };
  }
  function focus(p) {
    const b = bounds([p]), side = { palm: .2, back: Math.PI - .2 }[p.side], t = { x: b.c[0], y: b.c[1], z: b.c[2], size: Math.min(26, Math.max(7.5, b.s * 1.5)) };
    if (side != null && S.mode === 'explore' && Math.cos(cam.yaw - side) < .25) { t.yaw = side; t.pitch = .08; }
    flyTo(t);
  }
  const REGION = { all: HOME, wrist: { x: 0, y: -.6, z: 0, size: 13 }, thumb: { x: 2.2, y: 3, z: .5, size: 15 }, fingers: { x: 0, y: 9.5, z: .3, size: 20 } };

  // ---------- drawing
  let time = 0, last = 0, playing = false, dirn = 1, tShown = S.t, act = 0, raf = 0, settle = 0;
  let shownState = {}; const haze = [.06, .19, .205];
  function drawList(pick) {
    const L = [], mv = S.mode === 'move', T = mv ? team() : null, on = mv ? new Set([...T.main, ...T.help]) : null, br = mv ? new Set(T.stop) : null, far = Math.max(tShown, .001);
    for (const m of meshes) {
      const p = m.part, d = { m, col: m.col, kind: KIND[m.spot ? 'spot' : m.layer], alpha: 1, dim: 0 }, sel = S.sel === p.id;
      if (m.spot) { if (pick || !sel) continue; if (m.spot && mv) continue; L.push(d); continue; }
      let v;
      if (mv && !S.solo) v = m.layer === 'bone' || on.has(p) || br.has(p) || m.layer === 'skin' || sel;
      else v = shown(p, m.layer) || sel;
      if (!v) { // hold on to faint bones so a single part never floats in space
        if (pick || m.layer !== 'bone' || S.mode === 'explore' && !S.solo && S.layers.includes('bone') && S.region === 'all') continue;
        d.alpha = .16; d.kind = 0; d.dim = .2; L.push(d); continue;
      }
      if (m.layer === 'skin') { if (pick) continue; d.alpha = sel ? .9 : .5; }
      if (m.layer === 'sleeve') { d.alpha = sel || S.solo ? .8 : .42; if (pick && !S.solo && !sel && S.layers.some(l => l !== 'sleeve' && l !== 'skin' && l !== 'bone')) continue; }
      if (mv) { if (on.has(p)) { d.glow = (T.main.includes(p) ? 1 : .45) * act; d.grow = .13 * (.25 + .75 * tShown) * act; } else if (m.layer === 'bone' && S.sel !== p.id) d.dim = .12; if (br.has(p)) { d.pick = Math.max(0, tShown - .35) * 1.1; } }
      if (S.sel) { if (sel) d.pick = 1; else if (m.layer !== 'skin') d.dim = Math.max(d.dim, .5); }
      if (pick) d.alpha = 1; L.push(d);
    }
    return L;
  }
  function poseNow() {
    shownState = S.mode === 'move' ? Pose.stateFor(rig, S.move, tShown) : {};
    if (blend) { const k = Math.min(1, (performance.now() - blend.t0) / 450), e = k * k * (3 - 2 * k); const s = Pose.blend(blend.from, shownState, e); if (k >= 1) blend = null; else { shownState = s; dirty = true; } }
    const M = Pose.pose(rig, shownState); for (let i = 0; i < M.length; i++) R.bones.set(M[i], i * 16);
  }
  let blend = null; const startBlend = () => { if (!calm.matches) blend = { from: shownState, t0: performance.now() }; };
  const wake = () => { dirty = true; if (!raf) raf = requestAnimationFrame(tick); };
  function tick(now) {
    raf = 0; const dt = Math.min(.05, (now - last) / 1000 || .016); last = now;
    if (fly) { const k = Math.min(1, (now - fly.t0) / fly.ms), e = 1 - Math.pow(1 - k, 3); for (const a in fly.end) cam[a] = fly.from[a] + (fly.end[a] - fly.from[a]) * e; if (k >= 1) fly = null; dirty = true; }
    if (!touching && (Math.abs(spin[0]) + Math.abs(spin[1]) > .0004)) { cam.yaw += spin[0]; cam.pitch = clampP(cam.pitch + spin[1]); const f = Math.pow(.02, dt); spin[0] *= f; spin[1] *= f; dirty = true; if (Math.abs(spin[0]) + Math.abs(spin[1]) <= .0004) markView(cam); }
    if (playing) { hold -= dt; if (hold <= 0) { S.t += dirn * dt / 2.1; if (S.t >= 1) { S.t = 1; dirn = -1; hold = .7; } if (S.t <= 0) { S.t = 0; dirn = 1; hold = .5; } } syncSlider(); dirty = true; }
    const want = S.t; if (Math.abs(want - tShown) > .0005) { tShown += (want - tShown) * Math.min(1, dt * 18); dirty = true; } else tShown = want;
    const goalAct = S.mode === 'move' && (playing || scrub || tShown > .02) ? 1 : 0; if (Math.abs(goalAct - act) > .01) { act += (goalAct - act) * Math.min(1, dt * 6); dirty = true; } else act = goalAct;
    if (act > 0 && !calm.matches) { time += dt; dirty = true; }
    if (dirty) { dirty = false; render(); settle = now; if (S.names) { $('#names').style.opacity = moving() ? .25 : 1; clearTimeout(nameT); nameT = setTimeout(placeNames, 180); } }
    if (dirty || fly || playing || touching || Math.abs(spin[0]) + Math.abs(spin[1]) > .0004) raf = requestAnimationFrame(tick);
  }
  const moving = () => fly || touching || playing || Math.abs(spin[0]) > .001; let hold = 0, scrub = false, nameT = 0;
  function render() {
    W = canvas.clientWidth; H = canvas.clientHeight; if (!W || !H) return; R.resize(W, H, Math.min(window.devicePixelRatio || 1, 2.5));
    const per = matrices(); poseNow(); R.frame(drawList(), view, proj, time, [dist + 1, dist + 14], haze); perPx = per;
  }
  let perPx = .05;
  canvas.addEventListener('webglcontextlost', e => e.preventDefault());
  canvas.addEventListener('webglcontextrestored', () => { R.setup(); wake(); });
  new ResizeObserver(() => { dockSize(); wake(); }).observe(app); new ResizeObserver(() => { dockSize(); wake(); }).observe($('#dock'));
  function dockSize() { app.style.setProperty('--dock', (wide() ? 0 : $('#dock').offsetHeight) + 'px'); }
  document.addEventListener('visibilitychange', () => { if (!document.hidden) wake(); });

  // ---------- touch
  const clampP = p => Math.max(-1.45, Math.min(1.45, p)), pts = new Map(); let touching = false, moved = 0, downAt = 0, pinch = null, lastTap = 0, tapT = 0, lastMove = 0;
  canvas.addEventListener('pointerdown', e => {
    canvas.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); touching = true; fly = null; spin = [0, 0];
    if (pts.size === 1) { moved = 0; downAt = performance.now(); } else { moved = 99; pinch = null; } wake();
  });
  canvas.addEventListener('pointermove', e => {
    const p = pts.get(e.pointerId); if (!p) return; const dx = e.clientX - p[0], dy = e.clientY - p[1]; moved += Math.abs(dx) + Math.abs(dy);
    if (pts.size === 1) {
      if (moved < 7) return; p[0] = e.clientX; p[1] = e.clientY;
      if (e.buttons & 2 || e.shiftKey) pan(dx, dy); else { cam.yaw -= dx * .0085; cam.pitch = clampP(cam.pitch + dy * .0075); spin = [-dx * .0085 * .6, dy * .0075 * .5]; lastMove = performance.now(); markView(cam); }
      if (moved > 60) hideHint();
    } else {
      p[0] = e.clientX; p[1] = e.clientY; const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]), c = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
      if (pinch) { zoom(pinch.d / d); pan(c[0] - pinch.c[0], c[1] - pinch.c[1]); } pinch = { d, c }; spin = [0, 0];
    } wake();
  });
  const up = e => {
    if (!pts.delete(e.pointerId)) return; pinch = null; if (pts.size) return; touching = false; if (performance.now() - lastMove > 60 || calm.matches) spin = [0, 0];
    if (e.type === 'pointerup' && moved < 9 && performance.now() - downAt < 600) tap(e.clientX, e.clientY); markView(cam); wake();
  };
  canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  canvas.addEventListener('contextmenu', e => e.preventDefault());
  canvas.addEventListener('wheel', e => { e.preventDefault(); fly = null; zoom(Math.exp(e.deltaY * .0015)); wake(); }, { passive: false });
  for (const g of ['gesturestart', 'gesturechange']) document.addEventListener(g, e => e.preventDefault());
  const zoom = k => { cam.size = Math.max(4, Math.min(42, cam.size * k)); };
  function pan(dx, dy) {
    const s = perPx, cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
    cam.x += (-dx * cy - dy * sy * sp) * s; cam.y += dy * cp * s; cam.z += (dx * sy - dy * cy * sp) * s;
    cam.x = Math.max(-8, Math.min(8, cam.x)); cam.y = Math.max(-11, Math.min(19, cam.y)); cam.z = Math.max(-6, Math.min(6, cam.z));
  }
  function hit(x, y) {
    const q = .5, g = R.ids(drawList(true), view, proj, W * q, H * q, S.mode === 'move' ? .13 * act : 0), cx = Math.round(x * q), cy = Math.round((H - y) * q), rad = 7; let best = null, bs = 1e9;
    for (let j = -rad; j <= rad; j++) for (let i = -rad; i <= rad; i++) {
      const X = cx + i, Y = cy + j; if (X < 0 || Y < 0 || X >= g.w || Y >= g.h) continue; const k = (Y * g.w + X) * 4, id = g.px[k] + g.px[k + 1] * 256; if (!id) continue;
      const d = Math.hypot(i, j), m = meshes[id - 1], thin = m.layer === 'ligament' || m.layer === 'tendon' || m.layer === 'band', s = d - (thin ? 1.6 : 0); if (s < bs) { bs = s; best = { m, b: g.px[k + 2] - 1 }; }
    } return best;
  }
  function tap(x, y) {
    const h = hit(x, y), now = performance.now(); hideHint();
    if (now - lastTap < 320 && h && S.sel) { lastTap = 0; focus(PART[S.sel]); return; } lastTap = now;
    if (h) select(h.m.part.id, h.m.layer, branchOf(h.b)); else if (S.sel) closeSheet();
  }

  // ---------- names on the model
  function placeNames() {
    const box = $('#names'); if (!S.names) { box.textContent = ''; return; } if (moving()) { clearTimeout(nameT); nameT = setTimeout(placeNames, 200); return; }
    const q = .4, g = R.ids(drawList(true), view, proj, W * q, H * q, 0), acc = new Map(); dirty = true; if (!raf) raf = 0;
    for (let y = 0; y < g.h; y += 2) for (let x = 0; x < g.w; x += 2) {
      const k = (y * g.w + x) * 4, id = g.px[k] + g.px[k + 1] * 256; if (!id) continue; const p = meshes[id - 1].part; let a = acc.get(p); if (!a) acc.set(p, a = []); a.push([x / q, H - y / q]);
    }
    const f = freeBox(), L = [], small = !wide(), cap = small ? 9 : 16, list = [...acc].map(([p, a]) => {
      const c = a.reduce((s, v) => [s[0] + v[0], s[1] + v[1]], [0, 0]).map(v => v / a.length); const at = a.reduce((b, v) => Math.hypot(v[0] - c[0], v[1] - c[1]) < Math.hypot(b[0] - c[0], b[1] - c[1]) ? v : b); return { p, n: a.length, at };
    }).filter(o => o.n > 5 && o.at[1] > f.t && o.at[1] < f.t + f.h - 8).sort((a, b) => (b.p.id === S.sel) - (a.p.id === S.sel) || b.n - a.n).slice(0, cap);
    box.textContent = ''; const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); box.append(svg);
    const mid = f.l + f.w / 2, cols = { l: [], r: [] }; list.sort((a, b) => a.at[0] - b.at[0]).forEach((o, i) => (i < list.length / 2 ? cols.l : cols.r).push(o));
    for (const s of ['l', 'r']) {
      const top = f.t + 24, bot = f.t + f.h - 26 - (S.sel ? 0 : s === 'l' ? 206 : 106), C = cols[s].sort((a, b) => a.at[1] - b.at[1]), gap = Math.max(42, 0); let y = top;
      while (C.length && top + (C.length - 1) * gap > bot) C.sort((a, b) => a.n - b.n).shift() && C.sort((a, b) => a.at[1] - b.at[1]);
      C.forEach((o, i) => { o.y = Math.max(y, Math.min(o.at[1], bot - (C.length - 1 - i) * gap)); y = o.y + gap; });
      for (const o of C) {
        const b = el('button', '', o.p.name); b.tabIndex = -1; b.style.top = o.y + 'px'; b.style[s === 'l' ? 'left' : 'right'] = '8px'; b.onclick = () => select(o.p.id, o.p.layer, ''); box.append(b);
        const r = b.getBoundingClientRect(), base = box.getBoundingClientRect(), x = s === 'l' ? r.right - base.left : r.left - base.left, ln = document.createElementNS(svg.namespaceURI, 'path');
        ln.setAttribute('d', `M${x} ${o.y}L${o.at[0]} ${o.at[1]}`); ln.setAttribute('stroke', '#f3ead6'); ln.setAttribute('stroke-width', '1.5'); ln.setAttribute('opacity', '.8'); svg.append(ln);
        const dot = document.createElementNS(svg.namespaceURI, 'circle'); dot.setAttribute('cx', o.at[0]); dot.setAttribute('cy', o.at[1]); dot.setAttribute('r', 3.5); dot.setAttribute('fill', '#f3ead6'); svg.append(dot);
      }
    }
    box.style.opacity = 1;
  }

  // ---------- controls
  const press = (b, v) => b.setAttribute('aria-pressed', !!v);
  const dot = l => { const d = el('i', 'dot'); d.style.setProperty('--c', LAYER[l].color); return d; };
  for (const [n, ls] of PRESETS) { const b = el('button', '', n); b.onclick = () => { S.layers = [...ls]; S.hidden = []; S.solo = null; S.sel = null; sync(); say(n + ' shown'); }; b.ls = ls; $('#presets').append(b); }
  for (const l of A.layers) { const b = el('button'); b.append(dot(l.id), l.name); b.l = l.id; b.onclick = () => { S.solo = null; S.layers = S.layers.includes(l.id) ? S.layers.filter(x => x !== l.id) : [...S.layers, l.id]; sync(); }; $('#layers').append(b); }
  { const b = el('button', '', 'Filter'); b.id = 'filterBtn'; b.onclick = () => openSheet('find'); $('#layers').append(b); }
  const seg = (box, key, opts, then) => { for (const [v, n] of opts) { const b = el('button', '', n); b.v = v; b.onclick = () => { S[key] = v; S.solo = null; sync(); then && then(v); }; $(box).append(b); } };
  seg('#region', 'region', [['all', 'All'], ['wrist', 'Wrist'], ['thumb', 'Thumb'], ['fingers', 'Fingers']], v => flyTo(REGION[v]));
  seg('#side', 'side', [['all', 'All'], ['palm', 'Palm'], ['back', 'Back'], ['deep', 'Deep']]);
  $('#clear').onclick = () => { showAll(); };
  function showAll() { const f = fresh(); S.layers = f.layers; S.hidden = []; S.region = S.side = 'all'; S.solo = null; $('#q').value = ''; sync(); flyTo(HOME); say('Everything is shown again'); }
  for (const b of $('#views').children) b.onclick = () => flyTo({ yaw: VIEWS[b.dataset.view][0], pitch: 0 });
  $('#resetBtn').onclick = () => { if (S.mode === 'explore') { S.sel = S.solo = null; showAll(); closeSheet(); } flyTo(S.mode === 'move' ? moveView() : HOME); };
  $('#namesBtn').onclick = () => { S.names = !S.names; press($('#namesBtn'), S.names); placeNames(); wake(); };
  $('#findBtn').onclick = () => { openSheet('find'); $('#q').focus(); };
  $('#helpBtn').onclick = () => openSheet('about');
  $('#banner').onclick = () => { if (S.solo) { S.solo = null; sync(); flyTo(HOME); } else showAll(); };
  for (const b of $('#tabs').children) b.onclick = () => setMode(b.dataset.mode);
  function hideHint() { if (!$('#hint').hidden) { $('#hint').hidden = true; store.set('wrist-hint', '1'); } }
  $('#hintOk').onclick = hideHint;
  const say = t => { $('#live').textContent = t; };

  // ---------- list
  const rows = [];
  for (const l of A.layers) {
    const ps = A.parts.filter(p => l.id === 'tendon' ? 0 : p.layer === l.id); if (!ps.length || l.id === 'skin') continue;
    const g = el('div'), h = el('div', 'grp'), t = el('h3', '', l.id === 'muscle' ? 'Muscles and their tendons' : l.name), all = el('button', 'plain', 'Hide all'); all.style.marginTop = 0; h.append(t, all);
    g.append(h, el('p', 'gp', l.plain)); all.onclick = () => { const ids = ps.map(p => p.id), any = ps.some(p => layersOf(p).some(x => shown(p, x))); if (any) S.hidden = [...new Set([...S.hidden, ...ids])]; else { S.hidden = S.hidden.filter(i => !ids.includes(i)); S.layers = [...new Set([...S.layers, ...(l.id === 'muscle' ? ['muscle', 'tendon'] : [l.id])])]; } S.solo = null; sync(); };
    for (const p of ps) {
      const r = el('div', 'row'), b = el('button', 'name'), s = el('span'), e = el('button', 'eye'); s.append(p.name, el('small', '', p.med)); b.append(dot(l.id), s); r.append(b, e);
      b.onclick = () => select(p.id, p.layer, '');
      e.onclick = () => { const vis = layersOf(p).some(x => shown(p, x)); S.solo = null; if (vis) S.hidden = [...S.hidden, p.id]; else { S.hidden = S.hidden.filter(i => i !== p.id); for (const x of layersOf(p)) if (!S.layers.includes(x)) { S.hidden = [...new Set([...S.hidden, ...A.parts.filter(o => o !== p && layersOf(o).includes(x) && !layersOf(o).some(y => S.layers.includes(y))).map(o => o.id)])]; S.layers = [...S.layers, x]; } if (!layersOf(p).some(x => shown(p, x))) S.region = S.side = 'all'; } sync(); };
      g.append(r); rows.push({ p, r, e, g, all, text: [p.name, p.med, p.what, p.does, l.name, p.region, p.from, p.to].join(' ').toLowerCase() });
    }
    $('#list').append(g);
  }
  const none = el('p', '', 'Nothing matches. Try a plain word such as thumb, bend or strap.'); none.hidden = true; $('#list').prepend(none);
  $('#q').oninput = () => syncList();
  $('#q').onkeydown = e => { if (e.key === 'Enter') { e.target.blur(); } };
  function syncList() {
    const q = $('#q').value.trim().toLowerCase().split(/\s+/).filter(Boolean); let n = 0; $('#filters').hidden = q.length > 0;
    const gs = new Map();
    for (const o of rows) {
      const m = q.every(w => o.text.includes(w)), vis = layersOf(o.p).some(x => shown(o.p, x)); o.r.hidden = !m; n += m; o.r.classList.toggle('on', vis); o.e.textContent = vis ? 'Hide' : 'Show'; o.e.setAttribute('aria-label', (vis ? 'Hide ' : 'Show ') + o.p.name);
      const g = gs.get(o.g) || { m: 0, v: 0, all: o.all }; g.m += m; g.v += vis; gs.set(o.g, g);
    }
    for (const [g, s] of gs) { g.hidden = !s.m; s.all.textContent = s.v ? 'Hide all' : 'Show all'; s.all.hidden = q.length > 0; g.querySelector('.gp').hidden = q.length > 0; } none.hidden = n > 0;
  }

  // ---------- sheets
  let opener = null;
  function openSheet(id) { for (const s of ['info', 'find', 'about']) $('#' + s).hidden = s !== id; if (id !== 'info') { opener = document.activeElement; S.sel = null; } if (id === 'find') syncList(); $('#' + id + ' .scroll').scrollTop = 0; $('#' + id + ' h2').focus({ preventScroll: true }); chrome(); wake(); }
  function closeSheet() { for (const s of ['info', 'find', 'about']) $('#' + s).hidden = true; S.sel = null; if (opener) { opener.focus({ preventScroll: true }); opener = null; } sync(); }
  for (const s of document.querySelectorAll('.sheet')) {
    s.querySelector('.close').onclick = closeSheet; let y0 = null; const g = s.querySelector('.grab'), h = s;
    h.addEventListener('touchstart', e => { const sc = s.querySelector('.scroll'); y0 = (!sc.contains(e.target) || sc.scrollTop <= 0) && e.target.type !== 'range' ? e.touches[0].clientY : null; }, { passive: true });
    h.addEventListener('touchend', e => { if (y0 != null && e.changedTouches[0].clientY - y0 > 90) closeSheet(); y0 = null; }, { passive: true });
  }
  addEventListener('keydown', e => { if (e.key === 'Escape') closeSheet(); });
  function chrome() { const open = ['info', 'find', 'about'].some(s => !$('#' + s).hidden); if (open) hideHint(); const w = wide(); $('#dock').style.visibility = open && !w ? 'hidden' : ''; $('#views').hidden = $('#tools').hidden = open && !w && $('#info').hidden; if (open && !w && !$('#info').hidden) $('#views').hidden = $('#tools').hidden = true; }

  function srcLinks(box, ids) {
    box.textContent = ids.length ? 'Checked against: ' : ''; ids.forEach((i, k) => { const s = A.sources[i]; if (!s) return; if (k) box.append(', '); const a = el('a', '', s.p || s.t); a.href = s.u; a.target = '_blank'; a.rel = 'noopener'; a.title = s.t; box.append(a); });
  }
  function select(id, layer, branch) {
    const p = PART[id]; if (!p) return; if (playing) stop(); opener = null; S.sel = id; S.branch = branch || '';
    const cord = p.layer === 'muscle' && layer === 'tendon';
    $('#iName').textContent = p.name; const med = $('#iMed'); med.textContent = ''; med.append(dot(p.layer), `${p.med}. ${{ bone: 'Bone', ligament: 'Ligament', muscle: 'Muscle', band: 'Band that guides tendons', sleeve: 'Slippery sleeve', skin: 'Skin' }[p.layer]}.`);
    const br = $('#iBranch'), groupy = p.region === 'fingers' && branch; br.hidden = !(cord || groupy);
    br.textContent = cord ? `You tapped its tendon${groupy ? ' to the ' + branch : ''}: the cord that carries this muscle\u2019s pull.` : groupy ? `You tapped the one in the ${branch}.` : '';
    $('#iWhat').textContent = p.what; $('#iDoes').textContent = p.does;
    const acts = $('#iActs'); acts.textContent = '';
    const mv = [...(p.moves || []), ...(p.assist || []), ...(p.brakes || [])][0];
    if (mv) { const b = el('button', 'main', (p.brakes || []).includes(mv) ? 'Watch it hold' : 'Watch it work'); b.onclick = () => { closeSheet(); S.solo = null; setMode('move', mv, true); }; acts.append(b); }
    if (S.mode === 'explore') {
      const so = el('button', '', S.solo === id ? 'Show the rest' : 'Show only this'); so.onclick = () => { S.solo = S.solo === id ? null : id; select(id, layer, branch); if (S.solo) focus(p); }; acts.append(so);
      const hi = el('button', '', 'Hide'); hi.onclick = () => { S.hidden = [...S.hidden, id]; S.solo = null; closeSheet(); say(p.name + ' hidden'); }; acts.append(hi);
    }
    const dl = $('#iMore'); dl.textContent = ''; const add = (t, d) => { if (!d) return; const w = el('div'); w.append(el('dt', '', t), el('dd', '', d)); dl.append(w); };
    add('Feel it on yourself', p.feel); add('Why it matters', p.why);
    const names = k => (p[k] || []).map(m => MOVE[m].name.toLowerCase()).join(', '); add('Main mover for', names('moves')); add('Also helps', names('assist')); add('Stops you going too far when you', names('brakes'));
    if (p.layer === 'muscle') { const has = k => p.meshes.some(m => m.spot === k) && S.mode === 'explore'; add('Starts at' + (has('o') ? ' (orange patch)' : ''), p.from); add('Pulls on' + (has('e') ? ' (blue patch)' : ''), p.to); add('Switched on by', p.nerve); } else if (p.from) { add(p.layer === 'ligament' ? 'Runs from' : 'From', p.from); add('To', p.to); }
    const bu = $('#iBuilt'); bu.hidden = !p.built; bu.textContent = p.built ? 'The source atlas doesn\u2019t include this one. We drew it from published descriptions, so its position is right but its exact outline is a simplification.' : '';
    srcLinks($('#iSrc'), p.src || []); openSheet('info'); sync(); say(`${p.name}. ${p.does}`);
    // turn or move the model only if the chosen part would be hard to see
    const b = bounds([p]), f = freeBox(), c = project(b.c), off = c[0] < f.l + 20 || c[0] > f.l + f.w - 20 || c[1] < f.t + 10 || c[1] > f.t + f.h - 10 || b.s / cam.size < .13; if (off || layer === p.layer && branch === '') focus(p);
  }

  // ---------- movement
  const MV = { flex: [1.2, .12, 3.4, 4.6, 23], extend: [1.2, .12, 3.4, -3.6, 23], radial: [0, .1, 4.4, 0, 25], ulnar: [0, .1, 4.2, 0, 26], dart: [.8, .1, 3.6, 0, 25], fist: [.6, .12, 1.6, 0, 21], open: [2.5, .12, 3.4, 0, 24], spread: [Math.PI, .05, 4.4, 0, 25], pinch: [.35, .1, 3, 0, 23] };
  const moveView = () => { const v = MV[S.move]; return { yaw: v[0], pitch: v[1], x: 0, y: v[2], z: v[3], size: v[4] }; };
  $('#moreBtn').onclick = () => { const d = $('#moreMove'); d.hidden = !d.hidden; $('#moreBtn').textContent = d.hidden ? 'More' : 'Less'; $('#moreBtn').setAttribute('aria-expanded', !d.hidden); };
  const PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3.5v17l15-8.5z"/></svg>', PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h5v18H5zM14 3h5v18h-5z"/></svg>';
  for (const m of A.moves) { const b = el('button', '', m.name); b.m = m.id; b.onclick = () => setMode('move', m.id, true); $('#moves').append(b); }
  const amt = $('#amount'); amt.oninput = () => { stop(); scrub = true; S.t = amt.value / 1000; syncSlider(true); wake(); }; amt.onchange = () => { scrub = false; wake(); };
  $('#play').onclick = () => playing ? stop() : play();
  function play() { playing = true; if (S.t >= .99) dirn = -1; else dirn = 1; hold = 0; $('#play').innerHTML = PAUSE; $('#play').setAttribute('aria-label', 'Pause'); wake(); }
  function stop() { playing = false; $('#play').innerHTML = PLAY; $('#play').setAttribute('aria-label', 'Play'); }
  function syncSlider(user) {
    if (!user) amt.value = Math.round(S.t * 1000); const m = MOVE[S.move], txt = m.dof === 'wrist' && S.move !== 'dart' ? Math.round(S.t * m.max) + '\u00b0' : Math.round(S.t * 100) + '%';
    if ($('#deg').textContent !== txt) { $('#deg').textContent = txt; amt.setAttribute('aria-valuetext', txt); }
  }
  function setMode(mode, move, go) {
    const change = mode !== S.mode || move && move !== S.move; if (change) startBlend(); if (!$('#info').hidden || !$('#find').hidden) closeSheet();
    S.mode = mode; if (move) S.move = move; S.sel = S.solo = null; if (change) { S.t = 0; tShown = 0; } stop(); sync(); syncSlider();
    if (mode === 'move') { flyTo(moveView(), 700); if (change || go) { if (!calm.matches) { play(); hold = .5; } else { S.t = 1; syncSlider(); } } say(MOVE[S.move].name + '. ' + MOVE[S.move].say); } else if (change) flyTo(HOME);
  }
  function syncMove() {
    const m = MOVE[S.move], T = team(); for (const b of $('#moves').children) { const on = b.m === S.move; if (on && b.getAttribute('aria-pressed') !== 'true') centre($('#moves'), b); press(b, on); }
    $('#say span').textContent = m.say; const t = $('#team'); if (t.k !== S.move) {
      t.k = S.move; t.textContent = ''; const grp = (n, ps, l) => { if (!ps.length) return; t.append(el('span', 'lab', n)); for (const p of ps) { const b = el('button'); b.append(dot(l), p.name); b.onclick = () => select(p.id, p.layer, ''); t.append(b); } };
      grp('Pulling', T.main, 'muscle'); grp('Helping', T.help, 'muscle'); grp('Holding back', T.stop, 'ligament'); t.scrollLeft = 0;
      const d = $('#moreMove'); d.textContent = ''; d.append(el('p', '', m.more), el('p', '', `Medical name: ${m.med}. ${m.typical}.`), el('p', '', `You use it for: ${m.use.charAt(0).toLowerCase() + m.use.slice(1)}.`)); const s = el('p', 'small'); srcLinks(s, m.src); d.append(s); d.hidden = true; $('#moreBtn').textContent = 'More'; $('#moreBtn').setAttribute('aria-expanded', false);
    }
  }

  const centre = (r, b) => requestAnimationFrame(() => r.scrollTo({ left: b.offsetLeft - r.offsetLeft - (r.clientWidth - b.offsetWidth) / 2, behavior: calm.matches ? 'auto' : 'smooth' }));

  // ---------- one place that makes the screen match the state
  function sync() {
    app.dataset.mode = S.mode; for (const b of $('#tabs').children) press(b, b.dataset.mode === S.mode); $('#explore').hidden = S.mode !== 'explore'; $('#move').hidden = S.mode !== 'move';
    const same = (a, b) => a.length === b.length && a.every(x => b.includes(x)); for (const b of $('#presets').children) { const on = same(b.ls, S.layers) && !S.hidden.length && !S.solo && S.region === 'all' && S.side === 'all'; if (on && b.getAttribute('aria-pressed') !== 'true') centre($('#presets'), b); press(b, on); }
    for (const b of $('#layers').children) if (b.l) press(b, S.layers.includes(b.l)); const filt = S.region !== 'all' || S.side !== 'all' || S.hidden.length; $('#filterBtn').textContent = filt ? 'Filter on' : 'Filter'; press($('#filterBtn'), filt);
    for (const b of $('#region').children) press(b, b.v === S.region); for (const b of $('#side').children) press(b, b.v === S.side); press($('#namesBtn'), S.names);
    const bn = $('#banner'), bits = []; if (S.region !== 'all') bits.push({ wrist: 'wrist', thumb: 'thumb', fingers: 'fingers' }[S.region]); if (S.side !== 'all') bits.push({ palm: 'palm side', back: 'back', deep: 'deep parts' }[S.side]);
    bn.hidden = S.mode !== 'explore' || !(S.solo || bits.length || S.hidden.length); bn.textContent = S.solo ? 'Showing one part. Show the rest' : (bits.length ? 'Showing ' + bits.join(', ') + ' only' : S.hidden.length + (S.hidden.length === 1 ? ' part hidden' : ' parts hidden')) + '. Show all';
    if (!$('#find').hidden) syncList(); if (S.mode === 'move') syncMove(); dockSize(); chrome(); wake();
  }

  // ---------- about
  { const b = $('#aBody'), p = t => b.append(el('p', '', t)), h = t => b.append(el('h3', '', t)), ul = a => { const u = el('ul'); a.forEach(t => u.append(el('li', '', t))); b.append(u); };
    h('What you are looking at'); p('A right wrist and hand, palm toward you, fingers up. The muscles that move it sit mostly in the forearm, so the model starts a short way below the wrist.');
    const u = el('ul'); for (const l of A.layers) { const li = el('li'); const s = el('b', '', l.name + '. '); li.append(s, l.plain); u.append(li); } b.append(u);
    h('How it works in one breath'); p('A muscle shortens. Its tendon pulls on a bone. The bone turns at a joint. Ligaments stop it from going too far.');
    h('Getting around'); ul(['Drag with one finger to turn. Pinch to zoom. Slide two fingers to move the model.', 'Tap a part to read about it. Double-tap to zoom in on it.', 'Turn layers on and off at the bottom. Filter narrows it to the wrist, thumb or fingers.', 'See it move plays each movement. Glowing parts are pulling. Drag the slider to go at your own speed.']);
    h('What is simplified'); ul(['The hand comes from one body. Yours will differ a little. About one person in seven has no palmaris longus at all.', 'Nerves and blood vessels are left out so the moving parts stay clear.', 'Bone sharing in forward, back and side movement follows measured averages. The amount the first row tips during side tilt, the triquetrum\u2019s share, a few millimetres of settling at the forearm joint, and the first row staying nearly still in a dart throw are drawn to match described behavior, not one exact measurement.', 'Two moon-bone straps, the finger rings and the two small C-shaped links were shaped by us from published descriptions.', 'Tendons bend with the hand, but their sliding is shown by moving light.']);
    p('This is for learning. It can\u2019t diagnose pain or an injury.');
    h('Where the 3D shapes come from'); const c = el('p'); const a = (t, u) => { const x = el('a', '', t); x.href = u; x.target = '_blank'; x.rel = 'noopener'; return x; };
    c.append('Adapted from ', a('Z-Anatomy, the libre 3D atlas of anatomy', 'https://www.z-anatomy.com'), ' (CC BY-SA 4.0) and ', a('BodyParts3D', 'https://lifesciencedb.jp/bp3d/'), ', \u00a9 The Database Center for Life Science, licensed under CC Attribution-Share Alike 2.1 Japan. The pieces were trimmed, smoothed, split into layers and given joints. This adapted model is shared under ', a('CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/'), '.'); b.append(c);
    h('Sources for the facts'); const s = el('ul'); for (const k in A.sources) { const x = A.sources[k], li = el('li'); li.append(a(x.t, x.u), x.p ? `. ${x.p}` : ''); s.append(li); } b.append(s);
  }

  stop(); sync(); syncSlider(); render(); $('#load').hidden = true; if (!store.get('wrist-hint')) $('#hint').hidden = false; markView(cam); wake();
  try { window.claude && window.claude.hot && window.claude.hot.ready && window.claude.hot.ready(); } catch { }
  window.__hand = { S, cam, flyTo, select, setMode, project, bounds, PART, rig, meshes, R, hit, get idle() { return !raf; }, set(t) { stop(); S.t = tShown = t; act = t > 0 ? 1 : 0; blend = null; syncSlider(); wake(); }, sync, wake };
})();
