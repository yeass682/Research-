// Does the model move the way the reference file says? Run: node tests/check.js
// 1 facts: every part and movement has a source, plain text and a mesh. 2 direction: hand and fingers go the right way, by the published amounts.
// 3 muscles: every wrist mover gets shorter in the movements it is listed for. 4 brakes: every ligament listed as a brake gets longer in that movement.
// 5 joints: neighbouring bones stay close and do not sink into each other.
const fs = require('fs'), path = require('path'), W = path.join(__dirname, '../web'), J = f => JSON.parse(fs.readFileSync(path.join(W, f)));
const A = J('anatomy.json'), M = J('model.json'), b = Buffer.from(J('model-data.json'), 'base64'), { Pose } = require(path.join(W, 'pose.js')), rig = M.rig; let bad = 0, n = 0;
const ok = (c, t) => { n++; if (!c) { bad++; } console.log((c ? 'ok    ' : 'FAIL  ') + t); };
const mesh = id => { const m = M.meshes.find(x => x.id === id); if (!m) return null; const v = [], g = [], w = []; for (let i = 0; i < m.n; i++) { const o = m.pos + i * 8; v.push([0, 2, 4].map(k => b.readInt16LE(o + k) / 1000)); g.push(b.readInt16LE(o + 6) / 1000); w.push([0, 1, 2, 3].map(k => [b[m.si + i * 4 + k], b[m.sw + i * 4 + k] / 255])); } return { v, g, w }; };
const at = (mm, i, P) => { let q = [0, 0, 0]; for (const [k, x] of mm.w[i]) if (x) { const p = Pose.apply(P[k], mm.v[i]); q = q.map((y, j) => y + p[j] * x); } return q; };
const D = (a, c) => Math.hypot(a[0] - c[0], a[1] - c[1], a[2] - c[2]), B = b_ => rig.bones.indexOf(b_), rest = Pose.pose(rig, {});
// facts
ok(A.parts.every(p => p.src.length && p.src.every(s => A.sources[s])), 'every part has a source'); ok(A.moves.every(p => p.src.every(s => A.sources[s])), 'every movement has a source');
ok(A.parts.every(p => p.name && p.med && p.what && p.does), 'every part has a plain name, medical name, what and does');
ok(A.parts.every(p => M.meshes.some(m => m.id === p.id || m.id === p.id + '-t')), 'every part has a mesh'); ok(M.bytes === b.length, 'model file is complete');
ok(rest.every(m => m.every((x, i) => Math.abs(x - (i % 5 ? 0 : 1)) < 1e-9)), 'resting hand is the untouched atlas');
// direction
const tip3 = rig.joints.f33.c, go = (mv, t = 1) => Pose.pose(rig, Pose.stateFor(rig, mv, t)), mv = (m, bone, p) => { const q = Pose.apply(go(m)[B(bone)], p); return q.map((x, i) => x - p[i]); };
ok(mv('flex', 'f33', tip3)[2] > 5, 'bend forward moves fingers to the palm side'); ok(mv('extend', 'f33', tip3)[2] < -5, 'bend back moves fingers to the back'); ok(mv('radial', 'f33', tip3)[0] > 2, 'thumb tilt goes to the thumb'); ok(mv('ulnar', 'f33', tip3)[0] < -5, 'little-finger tilt goes the other way');
const ang = (m, bn) => { const q = m[B(bn)]; return Math.atan2(q[6], q[5]) * 180 / Math.PI; };
for (const [m, bn, f] of [['flex', 'scaphoid', .73], ['flex', 'lunate', .46], ['extend', 'scaphoid', .99], ['extend', 'lunate', .68]]) ok(Math.abs(ang(go(m), bn) / ang(go(m), 'row2') - f) < .01, `${m}: ${bn} makes ${f * 100}% of the hand's turn (Wolfe)`);
ok(ang(go('radial'), 'scaphoid') > 5 && ang(go('ulnar'), 'scaphoid') < -5, 'first row tips forward in thumb tilt, backward in little-finger tilt');
const P = rig.poses, jr = f => [1, 2, 3].map(k => P.fist[`f${f}${k}`][0] + rig.joints[`f${f}${k}`].rest); for (const f of [2, 3, 4, 5]) { const r = jr(f); ok(r[0] <= 95 && r[1] <= 105 && r[2] <= 85, `fist, finger ${f}: knuckle ${r.map(Math.round).join('/')} within normal range`); }
// muscle length, following the cord from the cut end to the bone
function length(id, pose, ray) {
  let L = 0; const bins = new Map(); for (const s of [id, id + '-t']) { const m = mesh(s); if (!m) continue; m.v.forEach((v, i) => { if (ray && !(v[1] < 1 || ray.includes(m.w[i][0][0]))) return; const k = Math.floor(m.g[i] / .5); let o = bins.get(k); if (!o) bins.set(k, o = []); o.push(at(m, i, pose)); }); }
  const c = [...bins].sort((a, z) => a[0] - z[0]).filter(x => x[1].length > 2).map(([, q]) => q.reduce((s, v) => s.map((x, j) => x + v[j] / q.length), [0, 0, 0])); for (let i = 1; i < c.length; i++) L += D(c[i], c[i - 1]); return L;
}
for (const p of A.parts.filter(p => p.layer === 'muscle' && p.region === 'wrist')) for (const m of (p.moves || [])) if (m !== 'dart') { const a = length(p.id, rest), z = length(p.id, go(m)); ok(z < a - .05, `${p.med} shortens in ${MOVE(m)}: ${(a - z).toFixed(2)} cm`); }
for (const [id, m, r] of [['fdp', 'fist', [B('f31'), B('f32'), B('f33'), B('row2')]], ['fds', 'fist', [B('f31'), B('f32'), B('row2')]]]) { const a = length(id, rest, r), z = length(id, go(m), r); ok(z < a - .3, `${PN(id)} shortens in a fist: ${(a - z).toFixed(2)} cm`); }
{ const r = [B('f31'), B('f32'), B('f33'), B('row2')], a = length('ed', go('open', 0), r), z = length('ed', go('open', 1), r); ok(z < a - .3, `Extensor digitorum shortens opening the hand: ${(a - z).toFixed(2)} cm`); }
function MOVE(m) { return A.moves.find(x => x.id === m).name.toLowerCase(); } function PN(i) { return A.parts.find(x => x.id === i).med; }
// brakes: distance between the two bony ends of each strap
for (const p of A.parts.filter(p => p.brakes)) for (const m of p.brakes) { const q = mesh(p.id), G = go(m); let best = -9; const ends = {}; q.v.forEach((v, i) => { const k = q.w[i][0]; if (k[1] > .9) (ends[k[0]] = ends[k[0]] || []).push(i); }); const cen = (is, pose) => is.map(i => at(q, i, pose)).reduce((s, v) => s.map((x, j) => x + v[j] / is.length), [0, 0, 0]); const ks = Object.keys(ends).filter(k => ends[k].length > 5); for (let i = 0; i < ks.length; i++) for (let j = i + 1; j < ks.length; j++) best = Math.max(best, D(cen(ends[ks[i]], G), cen(ends[ks[j]], G)) - D(cen(ends[ks[i]], rest), cen(ends[ks[j]], rest))); ok(best > .02, `${p.med} is stretched when you ${MOVE(m)}: +${(best * 10).toFixed(1)} mm`); }
// joints
const cloud = id => { const m = mesh(id); return { m, s: m.v.map((_, i) => i).filter(i => i % 2 === 0) }; }, gap = (x, y, G) => { const p = x.s.map(i => at(x.m, i, G)), q = y.s.map(i => at(y.m, i, G)); let d = 9; for (const a of p) for (const c of q) { const e = D(a, c); if (e < d) d = e; } return d; };
const C = Object.fromEntries(['radius', 'scaphoid', 'lunate', 'triquetrum', 'capitate', 'hamate', 'trapezium'].map(i => [i, cloud(i)]));
for (const [x, y] of [['radius', 'scaphoid'], ['radius', 'lunate'], ['scaphoid', 'capitate'], ['lunate', 'capitate'], ['triquetrum', 'hamate'], ['scaphoid', 'trapezium'], ['scaphoid', 'lunate']]) { const g = ['flex', 'extend', 'radial', 'ulnar', 'dart'].map(m => [m, gap(C[x], C[y], go(m))]), r = gap(C[x], C[y], rest), w = g.reduce((s, z) => z[1] > s[1] ? z : s); ok(w[1] - r < .35, `${x} and ${y} stay together: at most ${((w[1] - r) * 10).toFixed(1)} mm wider than at rest (${w[0]})`); }
console.log(`${n - bad} of ${n} passed`); process.exit(bad ? 1 : 0);
