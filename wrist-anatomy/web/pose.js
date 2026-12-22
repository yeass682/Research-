// Turns a movement and an amount into one matrix per rigid bone group. No drawing code here, so tests can run it in Node.
(function (root) {
  const RAD = Math.PI / 180;
  const I = () => [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]; // column-major
  function mul(a, b) {
    const o = new Array(16);
    for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++)
      o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
    return o;
  }
  function turn(axis, deg, p) { // rotate about a line through p
    const l = Math.hypot(...axis) || 1, x = axis[0] / l, y = axis[1] / l, z = axis[2] / l;
    const c = Math.cos(deg * RAD), s = Math.sin(deg * RAD), t = 1 - c;
    const m = [t*x*x+c, t*x*y+s*z, t*x*z-s*y, 0, t*x*y-s*z, t*y*y+c, t*y*z+s*x, 0, t*x*z+s*y, t*y*z-s*x, t*z*z+c, 0, 0, 0, 0, 1];
    if (p) for (let r = 0; r < 3; r++) m[12 + r] = p[r] - (m[r] * p[0] + m[4 + r] * p[1] + m[8 + r] * p[2]);
    return m;
  }
  const apply = (m, p) => [0, 1, 2].map(r => m[r] * p[0] + m[4 + r] * p[1] + m[8 + r] * p[2] + m[12 + r]);

  // Share of the whole hand's movement each first-row bone makes.
  // Scaphoid and lunate, forward and back: Wolfe 2000. Side to side: Kaufmann 2005.
  // Triquetrum is set between them, and the size of the tip that goes with side tilt is illustrative (its direction is sourced).
  const SHARE = {
    scaphoid:   { flex: .73, ext: .99, rad: .40, uln: .14, tip: .55 },
    lunate:     { flex: .46, ext: .68, rad: .40, uln: .14, tip: .45 },
    triquetrum: { flex: .55, ext: .75, rad: .40, uln: .14, tip: .40 }
  };
  // flex: + palm toward forearm. dev: + toward the thumb. The pivot is the head of the capitate (origin).
  function wristTurn(flex, dev) { return mul(turn([1, 0, 0], flex), turn([0, 0, 1], -dev)); }

  // fingers: {joint: [bend, sideways, twist]} in degrees, relative to the model's resting hand
  function pose(rig, s) {
    const flex = s.flex || 0, dev = s.dev || 0, F = s.fingers || {}, M = {}, dart = s.dart ? .25 : 1;
    M.root = I();
    for (const b of ['scaphoid', 'lunate', 'triquetrum']) {
      const k = SHARE[b], f = flex * (flex > 0 ? k.flex : k.ext) * dart + dev * k.tip * dart, d = dev * (dev > 0 ? k.rad : k.uln);
      M[b] = wristTurn(f, d);
    }
    M.row2 = wristTurn(flex, dev);
    // Keep the scaphoid seated on the radius as the hand bends back or tilts to the little finger (up to 3.5 mm, fitted to this hand's bones).
    const seat = .35 * Math.max(0, -flex) / 65 + .1 * Math.max(0, -dev) / 35;
    for (const b of ['scaphoid', 'lunate', 'triquetrum', 'row2']) M[b][13] -= seat;
    const parent = { mc1: 'row2', t1: 'mc1', t3: 't1', mc4: 'row2', mc5: 'row2', f21: 'row2', f31: 'row2', f41: 'mc4', f51: 'mc5' };
    for (const f of [2, 3, 4, 5]) { parent['f' + f + 2] = 'f' + f + 1; parent['f' + f + 3] = 'f' + f + 2; }
    for (const b of rig.bones) {
      if (M[b]) continue;
      const j = rig.joints[b], a = F[b] || [0, 0, 0];
      let m = mul(mul(turn(j.a, a[0], j.c), turn(j.b, a[1], j.c)), turn(j.u, a[2] || 0, j.c));
      M[b] = mul(M[parent[b]], m);
    }
    return rig.bones.map(b => M[b]);
  }
  function mix(a, b, t) {
    const o = {};
    for (const k of new Set([...Object.keys(a || {}), ...Object.keys(b || {})]))
      o[k] = [0, 1, 2].map(i => ((a && a[k] && a[k][i]) || 0) * (1 - t) + ((b && b[k] && b[k][i]) || 0) * t);
    return o;
  }
  // t runs 0..1 along the movement
  function stateFor(rig, move, t) {
    const P = rig.poses;
    switch (move) {
      case 'flex': return { flex: 75 * t };
      case 'extend': return { flex: -65 * t };
      case 'radial': return { dev: 19 * t };
      case 'ulnar': return { dev: -35 * t };
      case 'dart': return { flex: -40 + 80 * t, dev: 15 - 40 * t, dart: true, fingers: mix({}, P.hold, 1) };
      case 'fist': return { fingers: mix({}, P.fist, t) };
      case 'open': return { fingers: mix(P.curl, P.straight, t) };
      case 'spread': return { fingers: mix(P.straight, P.spread, t) };
      case 'pinch': return { fingers: mix({}, P.pinch, t) };
    }
    return {};
  }
  const blend = (a, b, t) => ({ flex: (a.flex || 0) * (1 - t) + (b.flex || 0) * t, dev: (a.dev || 0) * (1 - t) + (b.dev || 0) * t, dart: t < .5 ? a.dart : b.dart, fingers: mix(a.fingers, b.fingers, t) });
  root.Pose = { pose, stateFor, blend, mix, apply, mul, turn, SHARE };
})(typeof module !== 'undefined' ? module.exports : window);
