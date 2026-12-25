import sys
src,dst=sys.argv[1:3]; s=open(src).read()
def r(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:120]); s=s.replace(a,b)
r('trial 0.8.2','trial 0.9.0')
# ---------- helpers: every place knows which part of the country it belongs to
r("one.size = s * D; return one;","one.size = s * D; one.on = -1; one.back = (x, y, o) => { const X = (x - 500) / s, Y = r0 - (500 - y) / s, R = Math.sign(n) * sqrt(X * X + Y * Y); o[0] = l0 + Math.atan2(X, Y) / n / D; o[1] = Math.asin((C - (R * n) ** 2) / (2 * n)) / D; }; return one;")
r("const f = (lo, la, o) => { for (const p of P) { const l = p.wrap","const f = (lo, la, o) => { for (let i = 0; i < P.length; i++) { const p = P[i], l = p.wrap")
r("o[1] = p.at[1] + (o[1] - 500) * p.z; return; } } main(lo, la, o); }; f.size = main.size; return f; };","o[1] = p.at[1] + (o[1] - 500) * p.z; f.on = i; return; } } f.on = -1; main(lo, la, o); }; f.size = main.size; f.on = -1; f.zoom = i => i < 0 ? 1 : P[i].size; f.back = (x, y, o, i = -1) => { if (i < 0) return main.back(x, y, o); const p = P[i]; p.f.back(500 + (x - p.at[0]) / p.z, 500 + (y - p.at[1]) / p.z, o); }; return f; };")
r("all.push({ type: 'MultiPolygon', id: id[i], properties: p, arcs: A }); }","f(v.label[i * 3] / 1e6, v.label[i * 3 + 1] / 1e6, q); all.push({ type: 'MultiPolygon', id: id[i], properties: p, arcs: A, part: belongs[i] = f.on }); }")
r("const all = [], keys = Object.keys(cols);","const all = [], keys = Object.keys(cols), belongs = new Int8Array(W), of = [];")
r("|| gone && gone(P, v.start[i])) continue; order.push(i);","|| gone && gone(P, v.start[i])) continue; order.push(i); of.push(belongs[o]);")
r("return { all, arcs, order, upper, ms:","return { all, arcs, order, of, upper, ms:")
r("const t1 = performance.now(), all = K.all, nA = K.arcs.at.length - 1;","const t1 = performance.now(), make = async K => { const all = K.all, nA = K.arcs.at.length - 1;")
r("""    postMessage(r, [...new Set([...Object.values(r), ...Object.values(C)].filter(v => ArrayBuffer.isView(v)).map(v => v.buffer))]);
""","""    return r; };
    const loads = r => [...Object.values(r), ...Object.values(r.cols)].filter(v => ArrayBuffer.isView(v)).map(v => v.buffer);
    if (!e.data.split) { const r = await make(K); return postMessage(r, [...new Set(loads(r))]); }
    // one reading, one result for each part of the country asked for
    const many = []; for (const p of e.data.split) { const alone = e.data.split.length === 1 && K.all.every(g => g.part === p); many.push(await make(alone ? K : { ...K, all: K.all.filter(g => g.part === p), order: K.order.filter((_, i) => K.of[i] === p) })); } postMessage({ id, many }, [...new Set(many.flatMap(loads))]);
""")
r("if (points) { const o = new Float32Array(points.length); for (let i = 0; i < points.length; i += 2) { f(points[i], points[i + 1], q); o[i] = q[0]; o[i + 1] = q[1]; } return postMessage({ id, points: o }, [o.buffer]); }",
  "if (points) { const o = new Float32Array(points.length), on = new Int8Array(points.length / 2); for (let i = 0; i < points.length; i += 2) { f(points[i], points[i + 1], q); o[i] = q[0]; o[i + 1] = q[1]; on[i / 2] = f.on; } return postMessage({ id, points: o, on }, [o.buffer]); } if (e.data.plug) { const r = await self.mapPlugs[e.data.plug](e.data, { f, packed, breathe, ready }); return postMessage({ id, ...r.out }, r.move || []); }")
# ---------- main: parts that can be moved, resized and left out
r("const project = async list => { const f = new Float64Array(list.length * 2); list.forEach((p, i) => { f[i * 2] = p[0]; f[i * 2 + 1] = p[1]; }); return (await run({ points: f }, () => -1)).points; };",
"""const place0 = list => { const f = new Float64Array(list.length * 2); list.forEach((p, i) => { f[i * 2] = p[0]; f[i * 2 + 1] = p[1]; }); return run({ points: f }, () => -1); }, project = async list => (await place0(list)).points;
  // ---- parts of the country that sit in a place of their own. The shapes keep the spot they were cut for; a part only carries how far it was moved and how much it was resized
  const MAIN = { i: -1, id: '', s: 1, dx: 0, dy: 0, on: true, still: true }, PARTS = (o.parts || []).filter(p => !p.drop).map((p, i) => ({ ...p, i, s: 1, dx: 0, dy: 0, still: true, on: !(o.without || []).includes(p.id) })), partOf = i => i < 0 || i === undefined ? MAIN : PARTS[i];
  const mine = (P, x, y) => P.still ? [x, y] : [(x - P.dx) / P.s, (y - P.dy) / P.s], world = (P, x, y) => P.still ? [x, y] : [x * P.s + P.dx, y * P.s + P.dy], worldBox = (P, b) => !b || P.still ? b : [b[0] * P.s + P.dx, b[1] * P.s + P.dy, b[2] * P.s + P.dx, b[3] * P.s + P.dy];
  const own4 = (P, v) => { if (P.still) return v; const c = Math.cos(v.a || 0), s = Math.sin(v.a || 0); return { k: v.k * P.s, a: v.a, x: (v.x - (P.dx * c - P.dy * s)) / P.s, y: (v.y - (P.dx * s + P.dy * c)) / P.s, w: v.w / P.s, h: v.h / P.s }; };
  // work of one part, drawn with that part's own view
  const within = (o, P, v, f) => { if (P.still) return f(o, v); const q = [], l = own4(P, v); f(q, l); for (const [n, g] of q) o.push([n, () => { aim(l); g(); aim(v); }]); };
  let lifted = null, live = null; // lifted: a part in the hand, left out of the ready pictures. live: drawn in every frame, on top""")
r("const ask1 = (c, tol) => {","const ask1 = (c, tol, split = [c.part ?? -1]) => {")
r("cols: l.cols || {}, skip: l.skip, tol } : {","cols: l.cols || {}, skip: l.skip, tol, split } : {")
a=s.index("let g = null; const size = b =>"); b=s.index("l.about = q.about; }")
s=s[:a]+"""let g = null; const size = b => (b[2] - b[0]) * (b[3] - b[1]);
    // the parts a box touches, and the land around them when no part holds all of it
    const touch = b => { const r = []; let all = false; for (const p of PARTS) for (const t of p.is[2] > 180 ? [0, 360] : [0]) { const w = b[0] + t, e = b[2] + t; if (w <= p.is[2] && e >= p.is[0] && b[1] <= p.is[3] && b[3] >= p.is[1]) { if (!r.includes(p.i)) r.push(p.i); if (w >= p.is[0] && e <= p.is[2] && b[1] >= p.is[1] && b[3] <= p.is[3]) all = true; } } if (!all) r.unshift(-1); return r; }, list = [];
    for (let i = 0; i < n; i++) { const b = [0, 1, 2, 3].map(j => B[i * 4 + j] / 1e6), c = q.start[i + 1] - q.start[i], u = g && [Math.min(g.box[0], b[0]), Math.min(g.box[1], b[1]), Math.max(g.box[2], b[2]), Math.max(g.box[3], b[3])], on = touch(b), sig = String(on); if (g && g.places + c <= most && (l.pack.whole || sig === g.sig && size(u) < (g.land + size(b)) * 2.5)) { g.groups.push(i); g.box = u; g.places += c; g.land += size(b); for (const p of on) if (!g.on.includes(p)) g.on.push(p); } else list.push(g = { groups: [i], box: b, places: c, land: size(b), on, sig }); }
    for (const g of list) { const kin = g.on.map(p => cells[g.groups[0] + (p < 0 ? '' : '.' + p)] = { groups: g.groups, places: g.places, part: p, box: p >= 0 && (l.pack.whole || g.on.length > 1) ? PARTS[p].fit : l.pack.whole ? null : g.on.length > 1 ? [Math.max(g.box[0], o.box[0]), Math.max(g.box[1], o.box[1]), Math.min(g.box[2], o.box[2]), Math.min(g.box[3], o.box[3])] : g.box }); if (kin.length > 1) for (const c of kin) c.kin = kin; } """+s[b:]
r("cells: Object.entries(l.cells).map(([id, c]) => ({ id, ...c, level: i, state: 0, a: 0, seen: 0 })) }));","cells: Object.entries(l.cells).map(([id, c]) => Object.assign(c.groups ? c : { ...c }, { id, level: i, state: 0, a: 0, seen: 0, P: partOf(c.part) })) })); for (const l of L) { l.all = l.cells; l.cells = l.all.filter(c => c.P.on); }")
r("const cellBox = async () => { const list = [], back = []; for (const l of L) for (const c of l.cells)","const cellBox = async () => { const list = [], back = []; for (const l of L) for (const c of l.all)")
r("c.b = B; if (c.groups)","c.b0 = B; c.b = worldBox(c.P, B); if (c.groups)")
r("const w = Math.log(wish(k)), far =","const w = Math.log(wish(k * c.P.s)), far =")
r("|| !c.d) return; const w = wish(k), t = pick(c, k).d.tol;","|| !c.d) return; const z = k * c.P.s, w = wish(z), t = pick(c, z).d.tol;")
r("if (t < w && pick(c, k).d.ix.length < 6e4) return; c.asking = 1; run(ask1(c, detail(k * (t > w ? 2 : 1)))","if (t < w && pick(c, z).d.ix.length < 6e4) return; c.asking = 1; run(ask1(c, detail(z * (t > w ? 2 : 1)))")
r("() => !c.want).then(d => { if (c.state","() => !c.want).then(d => { if (d.many) d = d.many[0]; if (c.state")
r("const u = above(d.mid[i * 3], d.mid[i * 3 + 1]); K[i]","const u = above(...world(c.P, d.mid[i * 3], d.mid[i * 3 + 1])); K[i]")
r("y: d.mid[i * 3 + 1], box: d.box, i })","y: d.mid[i * 3 + 1], box: d.box, i, part: c.P.i })")
a=s.index("  const get = (c, near = 0) =>"); b=s.index("  const far = c =>")
s=s[:a]+"""  const get = c => { if (c.state || !c.P.on) return; const kin = c.kin ? c.kin.filter(q => !q.state && q.P.on) : [c], t = performance.now(); for (const q of kin) { q.state = 1; q.asked = t; } run(ask1(c, detail(k * c.P.s * (c.want ? 1.6 : 2.6)), kin.map(q => q.part ?? -1)), () => (kin.some(q => q.want) ? 0 : 1e6) + far(c), () => !kin.some(q => q.want || q.soon || q.need)).then(d => { kin.forEach((q, i) => { if (q.P.on) toChip(q, d.many ? d.many[i] : d); else q.state = 0; }); ask(); }, e => { for (const q of kin) q.state = e ? 9 : 0; if (e) { m.errors.push(c.id + ' ' + e.message); o.onerror && o.onerror(e); } }); };
"""+s[b:]
r("get(c, 1); }","get(c); }")
# view
r("if (o.room) { for (let i = 0; i < 4; i++) frame[i] = o.room[i]; }","if (o.room) { for (let i = 0; i < 4; i++) frame[i] = o.room[i]; }\n  const frame0 = frame.slice(); // the room everything needs: the land, and every side map in use with its name\n  const measure = () => { if (!o.land) return; const f = o.land.slice(); for (const P of PARTS) if (P.on) { const b = P.box; f[0] = Math.min(f[0], b[0]); f[1] = Math.min(f[1], b[1]); f[2] = Math.max(f[2], b[2]); f[3] = Math.max(f[3], b[3]); } for (let i = 0; i < 4; i++) frame[i] = f[i]; };")
r("const cones = o.upright ? (() => {","let cones = null; const sides = (() => {")
r("return [...(o.parts || []).filter(p => !p.drop).map(p => {","return [...PARTS.map(p => {")
r("{ x: 500, y: 500 - h }]; })() : null;","""{ x: 500, y: 500 - h }]; })();
  // where every part sits now. Its box holds the shapes and the name under them
  const settleParts = () => { PARTS.forEach((P, i) => { const c = sides[i], b = c.b, n = P.name; P.still = P.s === 1 && !P.dx && !P.dy; P.land = worldBox(P, b); P.box = P.land.slice(); if (n) { P.box[3] += 26; P.box[0] = Math.min(P.box[0], P.at[0] * P.s + P.dx - 32); P.box[2] = Math.max(P.box[2], P.at[0] * P.s + P.dx + 32); } }); cones = o.upright ? sides.map((c, i) => { const P = PARTS[i]; if (!P) return c; const [x, y] = world(P, c.x, c.y); return { x, y, b: worldBox(P, c.b), P }; }).filter(c => !c.P || c.P.on) : null;
    for (const l of L) for (const c of l.all) if (c.part >= 0 && c.b0) c.b = worldBox(c.P, c.b0); for (const [, p] of pin) p.b = worldBox(p.c.P, p.b0); for (const q of o.places || []) if (q.P) { const w = world(q.P, q.x0, q.y0); q.x = w[0]; q.y = w[1]; q.off = !q.P.on; } measure(); };
  settleParts();""")
r("(c.typical || l.typical || 1) * z >= l.px","(c.typical || l.typical || 1) * c.P.s * z >= l.px")
# drawing
r("const fillView = (o, c, a, v) => { c = c.cuts","const fillView = (o, c, a, v) => within(o, c.P, v, (o, v) => { c = c.cuts")
r("fillCell(o, c, a, r[j], r[j + 1]); };","fillCell(o, c, a, r[j], r[j + 1]); });")
r("const edgeCell = (o, c, a, k, v) => { c = pick(c, k);","const edgeCell = (o, c, a, k, v) => within(o, c.P, v, (o, v) => { k = v.k; c = pick(c, k);")
r("near(c.d.edgeParts, v, 3 / v.k)); };","near(c.d.edgeParts, v, 3 / v.k)); });")
r("const coarse = (o, k, v) => { for (const b of L[first].cells) if (b.state === 3) { const c = pick(b, k); const q = R * res;","const coarse = (o, z, v0, only) => { for (const b of L[first].cells) if (b.state === 3 && (only ? b.P === only : b.P !== lifted || bare) && inView(b.b, v0)) within(o, b.P, v0, (o, v) => { const k = v.k, c = pick(b, k); const q = R * res;")
r("clamp(.6 + k / k0 / 12, .6, 1.8)","clamp(.6 + z / k0 / 12, .6, 1.8)")
r("near(c.d.edgeParts, v, 4 / k)); } };","near(c.d.edgeParts, v, 4 / k)); }); };")
r("const scene = (v, solid, list) => {","const scene = (v, solid, list, only) => {")
r("for (const c of l.cells) if (has(c)) show.push(c);","for (const c of l.cells) if (has(c) && c.P !== lifted) show.push(c);")
r("{ const g = pick(p.c, v.k); fillCell(o, g, 1, g.d.start[p.i], g.d.start[p.i + 1]); }","within(o, p.c.P, v, (o, v) => { const g = pick(p.c, v.k); fillCell(o, g, 1, g.d.start[p.i], g.d.start[p.i + 1]); });")
r("if (!bare) coarse(o, v.k, v); return o; };","if (!bare) coarse(o, v.k, v, only); return o; };")
r("for (const c of q.cells) if ((q.plain || allowed(q.i)) && inView(c.b, v) &&","for (const c of q.cells) if (c.P !== lifted && (q.plain || allowed(q.i)) && inView(c.b, v) &&")
r("const stampOf = (c, z) => [c.turn, pick(c, z).d.tol], stale = (s, c, z) => !s || s[0] !== c.turn || s[1] > wish(z) * 1.001 && pick(c, z).d.tol < s[1];","const stampOf = (c, z) => [c.turn, pick(c, z * c.P.s).d.tol], stale = (s, c, z) => !s || s[0] !== c.turn || s[1] > wish(z * c.P.s) * 1.001 && pick(c, z * c.P.s).d.tol < s[1];")
r("pick(later[0].c, k).d.tol < wish(k) * 2.5","pick(later[0].c, k * later[0].c.P.s).d.tol < wish(k * later[0].c.P.s) * 2.5")
r("if (bare) { const q = []; coarse(q, k, view()); q.forEach(w => w[1]()); }","if (bare) { const q = []; coarse(q, k, view()); q.forEach(w => w[1]()); } else if (live) { for (const w of scene(view(), true, L.flatMap(l => l.cells.filter(c => c.P === live && c.want)), live)) w[1](); if (live !== lifted && spareTime) live = null; else if (live !== lifted) more = true; }")
r("const q = [], g = pick(hv.c, k), d = g.d; fillCell(q, g, st.hover[1], d.start[hv.i], d.start[hv.i + 1], hv.i); q.forEach(w => w[1]()); ring(hv); }","const P = hv.c.P, q = [], g = pick(hv.c, k * P.s), d = g.d; if (!P.still) aim(own4(P, view())); fillCell(q, g, st.hover[1], d.start[hv.i], d.start[hv.i + 1], hv.i); q.forEach(w => w[1]()); ring(hv); if (!P.still) aim(view()); }")
# words
r("const [name, , , pop, sec] = p; const from","const [name, , , pop, sec] = p; if (p.off) continue; const from")
r("    for (const x of extras) if (x.words) x.words(add);","    for (const P of PARTS) if (P.on && P.name) add('side' + P.id, P.at[0] * P.s + P.dx, P.land[3] + 13 / Math.max(1, k * .9), P.name, '', 'area');\n    for (const x of extras) if (x.words) x.words(add);")
r("const d = c.d, w = d.mid[i * 3 + 2] * k, x = d.mid[i * 3], y = d.mid[i * 3 + 1];","const d = c.d, P = c.P, w = d.mid[i * 3 + 2] * k * P.s, x = d.mid[i * 3] * P.s + P.dx, y = d.mid[i * 3 + 1] * P.s + P.dy;")
r("const bh = (d.box[i * 4 + 3] - d.box[i * 4 + 1]) * k;","const bh = (d.box[i * 4 + 3] - d.box[i * 4 + 1]) * k * P.s;")
r("if (inside(c.d.mid[i * 3], c.d.mid[i * 3 + 1])) put(c, i, L[c.level]);","if (inside(...world(c.P, c.d.mid[i * 3], c.d.mid[i * 3 + 1]))) put(c, i, L[c.level]);")
r("const l = L[c.level]; if (c.typical * k * 6 < 34) continue; const cr = crowds(c.d); for (let g = 0; g < cr.length; g += 5) if (cr[g] * k >= 34 && cr[g + 1] <= cx + EX && cr[g + 3] >= cx - EX && cr[g + 2] <= cy + EY && cr[g + 4] >= cy - EY)","const l = L[c.level], P = c.P, z = k * P.s; if (c.typical * z * 6 < 34) continue; const cr = crowds(c.d), x0 = (cx - EX - P.dx) / P.s, x1 = (cx + EX - P.dx) / P.s, y0 = (cy - EY - P.dy) / P.s, y1 = (cy + EY - P.dy) / P.s; for (let g = 0; g < cr.length; g += 5) if (cr[g] * z >= 34 && cr[g + 1] <= x1 && cr[g + 3] >= x0 && cr[g + 2] <= y1 && cr[g + 4] >= y0)")
r("list.some(q => q[1](c.d.mid[i * 3], c.d.mid[i * 3 + 1]))","list.some(q => q[1](...world(P, c.d.mid[i * 3], c.d.mid[i * 3 + 1])))")
r("const x = d.mid[i * 3], y = d.mid[i * 3 + 1]; if (d.mid[i * 3 + 2] * k < 70","const [x, y] = world(c.P, d.mid[i * 3], d.mid[i * 3 + 1]); if (d.mid[i * 3 + 2] * k * c.P.s < 70")
# pointing
r("const inPlace = (c, f, x, y) => { const","const inPlace = (c, f, X, Y) => { const [x, y] = mine(c.P, X, Y), { xy, ix, start } = c.d; const",1) if False else None
r("const inPlace = (c, f, x, y) => { const { xy, ix, start } = c.d;","const inPlace = (c, f, X, Y) => { const [x, y] = mine(c.P, X, Y), { xy, ix, start } = c.d;")
r("return -1; const b = c.d.box; for (let f = 0; f < c.d.N; f++) if (x >= b[f * 4] && x <= b[f * 4 + 2] && y >= b[f * 4 + 1] && y <= b[f * 4 + 3] && inPlace(c, f, x, y)) return f; return -1; };","return -1; const b = c.d.box, [X, Y] = mine(c.P, x, y); for (let f = 0; f < c.d.N; f++) if (X >= b[f * 4] && X <= b[f * 4 + 2] && Y >= b[f * 4 + 1] && Y <= b[f * 4 + 3] && inPlace(c, f, x, y)) return f; return -1; };")
r("const [x, y] = [d.mid[h.i * 3], d.mid[h.i * 3 + 1]], up","const [x, y] = world(h.c.P, d.mid[h.i * 3], d.mid[h.i * 3 + 1]), up")
r("let less = 0, n = 0; const v = d.v; if (v && v[h.i] === v[h.i]) for (let i = 0; i < d.N; i++) if (v[i] === v[i] && d.start[i + 1] > d.start[i]) { n++; if (v[i] > v[h.i]) less++; }","let less = 0, n = 0; const v = d.v, l = L[h.c.level], peers = l.pack && l.pack.whole ? l.cells.filter(c => c.d && c.d.v).map(c => c.d) : [d]; if (v && v[h.i] === v[h.i]) for (const e of peers) for (let i = 0; i < e.N; i++) if (e.v[i] === e.v[i] && e.start[i + 1] > e.start[i]) { n++; if (e.v[i] > v[h.i]) less++; }")
r("all: v ? Array.from(v).filter(q => q === q).sort((a, b) => a - b) : [],","all: v ? peers.flatMap(e => Array.from(e.v)).filter(q => q === q).sort((a, b) => a - b) : [],")
r("box: Array.from(d.box.subarray(h.i * 4, h.i * 4 + 4)), hit: h };","box: Array.from(worldBox(h.c.P, d.box.subarray(h.i * 4, h.i * 4 + 4))), part: h.c.P.id, x, y, hit: h };")
r("const l = L.find(q => q.name === level), b = Array.from(h.c.d.box.subarray(h.i * 4, h.i * 4 + 4)), cell","const l = L.find(q => q.name === level), b0 = Array.from(h.c.d.box.subarray(h.i * 4, h.i * 4 + 4)), b = worldBox(h.c.P, b0), cell")
r("pin.set(id, { c: h.c, i: h.i, b, cells","pin.set(id, { c: h.c, i: h.i, b, b0, cells")
# outside
r("unitKm: KM, project, mapAt,","""unitKm: KM, project: async list => { const p = await place0(list), o = p.points.slice(); p.on.forEach((i, n) => { const w = world(partOf(i), o[n * 2], o[n * 2 + 1]); o[n * 2] = w[0]; o[n * 2 + 1] = w[1]; }); return o; }, mapAt,
    // the side maps: where each one sits, how large, and whether it is in use
    get sides() { return PARTS.map(P => ({ id: P.id, name: P.name || P.id, on: P.on, at: [P.at[0] * P.s + P.dx, P.at[1] * P.s + P.dy], scale: P.s, home: P.at.slice(), box: P.box.slice(), land: P.land.slice(), moved: !P.still })); },
    // move or resize one: { at: [x, y], scale }. hold: it stays in the hand, so only this part is drawn again and again
    side(id, q = {}, hold = false) { const P = PARTS.find(p => p.id === id); if (!P) throw Error('no side map ' + id); const s = clamp(q.scale ?? P.s, .3, 5), h = [(sides[P.i].b[2] - sides[P.i].b[0]) / 2 * s, (sides[P.i].b[3] - sides[P.i].b[1]) / 2 * s], F = frame0, at = (q.at || [P.at[0] * P.s + P.dx, P.at[1] * P.s + P.dy]).map((v, i) => { const a = F[i] + Math.min(h[i], (F[i + 2] - F[i]) / 2), b = F[i + 2] - Math.min(h[i], (F[i + 2] - F[i]) / 2); return clamp(v, a, b); }); if (hold && lifted !== P) { lifted = live = P; era++; wide = null; } P.s = s; P.dx = at[0] - P.at[0] * s; P.dy = at[1] - P.at[1] * s; if (Math.abs(s - 1) < 1e-9 && Math.hypot(P.dx, P.dy) < 1e-6) { P.s = 1; P.dx = P.dy = 0; } if (!hold) { if (lifted === P) lifted = null; live = P; era++; wide = null; ringOf = null; } settleParts(); tell(null); m.relay = 1; ask(); return m; },
    // use only these side maps. What is left out is not read, drawn, named or counted
    use(ids) { const home = Math.abs(k / k0 - 1) < .001; for (const P of PARTS) P.on = ids.includes(P.id); for (const l of L) { for (const c of l.all) if (!c.P.on && c.state === 3) c.free(); l.cells = l.all.filter(c => c.P.on); } for (const [id, p] of pin) if (!p.c.P.on) pin.delete(id); settleParts(); tell(null); wide = null; era++; look++; m.relay = 1; const h = homeAt(frame); k0 = h.k; if (home) { k = h.k; cx = h.x; cy = h.y; } ask(); return m; }, get using() { return PARTS.filter(P => P.on).map(P => P.id); }, home(ms) { return go(frame, ms); },""")
r("async load(name) { const l = L.find(q => q.name === name); if (!l) throw Error('no level ' + name); while (!l.cells.every(c => c.d || c.state === 9))","async load(name) { const l = L.find(q => q.name === name); if (!l) throw Error('no level ' + name); while (!l.cells.every(c => c.d || c.state === 9))")
r("KM, relay() {","KM, parts: [MAIN, ...PARTS], own4, world, mine, aim, run, place0, box4: v => round4(v), inView, relay() {")
r("if (o.places) { const p = await project(o.places.map(q => [q[1], q[2]])); o.places.forEach((q, i) => { q.x = p[i * 2]; q.y = p[i * 2 + 1]; }); }","if (o.places) { const p = await place0(o.places.map(q => [q[1], q[2]])); o.places.forEach((q, i) => { q.x = q.x0 = p.points[i * 2]; q.y = q.y0 = p.points[i * 2 + 1]; q.P = partOf(p.on[i]); }); settleParts(); }")
r("L[first].cells.every(c => c.state === 3 && c.a > 0) ? r()","L[first].cells.every(c => c.state === 3 && (c.a > 0 || !c.want)) ? r()")
r("o.geo ? '\\n' + o.geo.reader : '', '\\n;('","o.geo ? '\\n' + o.geo.reader : '', '\\nself.mapPlugs = {};\\n' + (o.plugs || []).join('\\n'), '\\n;('")
r("let W = 1, Hh = 1, R = 1","let W = 1, Hh = 1, R = 1")
open(dst,'w').write(s)
s=open(dst).read()
r("const packed = async (file, layer, map) => {","""const source = async file => { const b = file.blob; let size = file.size || b && b.size, all = null; const get = async (a, z) => { if (b) { if (!asks.closed) try { return new Uint8Array(await b.slice(a, z).arrayBuffer()); } catch { asks.closed = 1; } return new Promise(y => { const n = ++asks.n; asks.set(n, y); postMessage({ read: [file.name, a, z], n }); }); } if (all) return all.slice(a, z); const r = await fetch(file.url, { headers: { range: `bytes=${a}-${z - 1}` } }), d = new Uint8Array(await r.arrayBuffer()); if (r.status !== 200) return d; all = d; return d.slice(a, z); }; if (!size) { const r = await fetch(file.url, { headers: { range: 'bytes=0-0' } }), c = r.headers.get('content-range'); if (c) size = +c.split('/')[1]; else size = (all = new Uint8Array(await r.arrayBuffer())).length; } return { size, get }; };
  const packed = async (file, layer, map) => {""")
a=s.index("const b = file.blob; let size",s.index("return (await packed(file)).layer(layer")); b=s.index("return map ? Geo.openYears(")
s=s[:a]+"const src = await source(file); "+s[b:]
r("Geo.openYears({ size, get }, { map }) : Geo.open({ size, get },","Geo.openYears(src, { map }) : Geo.open(src,")
r("{ f, packed, breathe, ready }","{ f, packed, source, breathe, ready }")
r("laidS === m.shown; laidK","laidS === m.shown && laidV === sideV; laidV = sideV; laidK")
r("let laidK = 0, laidF","let laidV = 0, laidK = 0, laidF")
r("  const settleParts = () => { PARTS","  let sideV = 0; const settleParts = () => { sideV++; PARTS")
r("P.land = worldBox(P, b);","P.base = b; P.land = worldBox(P, b);")
r("mine, aim, run, place0,","mine, aim, run, place0, frame0,")
r("m = { whole:","m = { files: o.geo && o.geo.files, whole:")
r("lift = c.state === 3 ? later : line0;","lift = c.state === 3 ? later : line0; d.part = c.P.i;")
open(dst,'w').write(s)
s=open(dst).read()
r("const opens = (l, c, z) => !(fig && fig.levels && !fig.levels.includes(l.name)) && (","let least = -1; const opens = (l, c, z) => !(fig && fig.levels && !fig.levels.includes(l.name)) && (l.i <= least || (")
r("(c.typical || l.typical || 1) * c.P.s * z >= l.px && W / z * KM <= l.span;","(c.typical || l.typical || 1) * c.P.s * z >= l.px && W / z * KM <= l.span);")
r("    // use only these side maps.","    // never show anything coarser than this level, however far out. Nothing: back to normal\n    least(name) { least = name ? L.findIndex(l => l.name === name) : -1; wide = null; era++; m.relay = 1; ask(); return m; },\n    // use only these side maps.")
open(dst,'w').write(s)
s=open(dst).read()
r("if (over) { m.relay = 1; for (const t of tags)","if (over) { m.relay = 1; if (kindred) for (const t of tags)")
r("same = laidK === k && laidF","kindred = laidF === figKey + look, same = laidK === k && laidF")
r("get using() {","pad(p) { const home = Math.abs(k / k0 - 1) < .001; o.pad = p; const h = homeAt(frame); k0 = h.k; if (home) { k = h.k; cx = h.x; cy = h.y; } ask(); return m; }, get using() {")
open(dst,'w').write(s)
s=open(dst).read()
# a side map lies on top of the country, so a tap belongs to the topmost part under the finger
a=s.index("for (const [, p] of pin) if (p.c.state === 3 && x > p.b[0]"); b=s.index("return null; };",a)
s=s[:a]+"""let best = null, bi = -1, top = -2; const see = (c, x, y) => { const p = c.part ?? -1; if (p <= top) return; const i = find(c, x, y); if (i >= 0) { best = c; bi = i; top = p; } };
    for (const [, p] of pin) if (p.c.state === 3 && x > p.b[0] && x < p.b[2] && y > p.b[1] && y < p.b[3] && inPlace(p.c, p.i, x, y)) for (const c of p.cells) see(c, x, y);
    for (let l = L.length - 1; l >= first; l--) for (const c of L[l].cells) if (c.want && c.a > .5) see(c, x, y);
    return best && !(best.keep && !best.keep[bi]) ? { c: best, i: bi } : """+s[b+7:]
open(dst,'w').write(s)
