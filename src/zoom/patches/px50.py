# px50.py map-zoom.js: a quicker opening. The answers the helpers give at every opening (indexes, places of boxes, the states) come ready-made from one small file,
# other shapes wait until the states are drawn, and the graphics programs are built side by side. Without that file, or with another map box or data file, all works as before
import sys
f=sys.argv[1]; s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# ready-made answers
r("  // ---- helpers that fetch and cut shapes, one job","""  // ---- ready-made answers to what every opening asks. They count only for the very same map box, parts and data files
  const hash = b => { let h = 2166136261; for (let i = 0; i < b.length; i++) h = Math.imul(h ^ b[i], 16777619); return h >>> 0; }, madeFor = () => String(hash(new TextEncoder().encode(JSON.stringify([o.box, o.parts, Object.entries(o.geo.files).map(([n, f]) => [n, f.size])])))), keyOf = j => j.index ? 'i ' + j.index.file.name + ' ' + (j.index.layer || '') : j.points ? 'p ' + j.points.length + ' ' + hash(new Uint8Array(j.points.buffer)) : j.geo ? 'c ' + j.geo.file.name + ' ' + j.geo.groups + ' ' + j.split : '';
  const made_ = await (async () => { if (!o.geo || !o.geo.opening) return null; try { const b = await o.geo.opening, n = new Uint32Array(b, 0, 1)[0], j = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))), T = { Float32Array, Float64Array, Uint32Array, Int32Array, Uint16Array, Int8Array, Uint8Array }, at = Math.ceil((n + 4) / 8) * 8; if (j.stamp !== madeFor()) return null; const back = v => { if (!v || typeof v !== 'object') return v; if (v.$) { const [t, p, l, all] = v.$, a = new T[t](b, at + p, l); if (l === all) return a; const w = new T[t](all); w.set(a); return w; } if (Array.isArray(v)) return typeof v[0] === 'object' ? v.map(back) : v; return Object.fromEntries(Object.entries(v).map(([k, x]) => [k, back(x)])); }; return new Map(j.answers.map(([k, v]) => [k, () => back(v)])); } catch { return null; } })();
  // ---- helpers that fetch and cut shapes, one job""")
# with the answers at hand the helpers start when the first picture stands, or as soon as somebody needs one
r("let came = [0, 0]; const crew = Array.from({ length: o.crew || clamp(navigator.hardwareConcurrency || 4, 1, 4) }, () => {","let came = [0, 0]; const crew = [], hire = () => { if (!crew.length) crew.push(...Array.from({ length: o.crew || clamp(navigator.hardwareConcurrency || 4, 1, 4) }, hand_)); }, hand_ = () => {")
r("w.postMessage({ box: o.box, parts: o.parts, start: o.geo && o.geo.wasm }); return w; });","w.postMessage({ box: o.box, parts: o.parts, start: o.geo && o.geo.wasm }); return w; }; if (!made_) hire();")
r("for (const j of none) j.no(null);","for (const j of none) j.no(null); if (line.length && !crew.length) { const shut = wait_(); if (shut && line.every(shut)) return; hire(); }")
r("  const run = (job, rank = () => 0, gone) => held(job)", """  const run = (job, rank = () => 0, gone) => { if (made_ && made_.size) { const k = keyOf(job), a = k && made_.get(k); if (a) { made_.delete(k); return Promise.resolve(a()); } } return ask_(job, rank, gone); };
  const ask_ = (job, rank, gone) => held(job)""")
# the states first: other shapes wait until they are drawn
r("  let line = [], rush = () => false;","  let line = [], rush = () => false, wait_ = () => false;")
r("let b = 0, r = Infinity; line.forEach((j, i) => { const q = j.rank();","let b = -1, r = Infinity; const shut = wait_(); line.forEach((j, i) => { if (shut && shut(j)) return; const q = j.rank();")
r("if (r >= 2e5 && crew.length > 2 &&","if (b < 0) return; if (r >= 2e5 && crew.length > 2 &&")
r("  const first = Math.max(0, L.findIndex(l => !l.plain));","  const first = Math.max(0, L.findIndex(l => !l.plain)), others_ = j => !!j.job.geo && j.job.lv !== first; wait_ = () => opening && !moving && performance.now() - T0 < 4000 && L[first].cells.some(c => c.want && !(c.a > 0)) && others_;")
r("skip: l.skip, tol, split } :","skip: l.skip, tol, split, lv: c.level } :")
# programs: ask for all at once, look at each only when it is first used
a=s.index("  const pr = {}, prog = k =>"); b=s.index("  const none = gl.createVertexArray(), M = ")
s=s[:a]+"""  const pr = {}, begun = {}, begin_ = k => begun[k] ||= (() => { const p = gl.createProgram(); SRC[k].forEach((s, i) => { const x = gl.createShader(i ? gl.FRAGMENT_SHADER : gl.VERTEX_SHADER); gl.shaderSource(x, s); gl.compileShader(x); gl.attachShader(p, x); }); gl.linkProgram(p); return p; })(), prog = k => pr[k] ||= (() => { const p = begin_(k); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(k + gl.getProgramInfoLog(p) + gl.getAttachedShaders(p).map(s => gl.getShaderInfoLog(s))); const u = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const a = gl.getActiveUniform(p, i).name; u[a] = gl.getUniformLocation(p, a); } return { p, u }; })();
  for (const k in SRC) if (k !== 'band' && k !== 'fillg') begin_(k); // the chip's compiler works on them side by side while the rest is set up
"""+s[b:]
# the states come ready-made at one lightness; the finer cut the helpers would have made follows when the first picture stands
r(").then(d => { kin.forEach((q, i) => { if (q.P.on) toChip(q, d.many ? d.many[i] : d); else q.state = 0; }); ask(); }",").then(d => { kin.forEach((q, i) => { if (q.P.on) toChip(q, d.many ? d.many[i] : d); else q.state = 0; }); if (d.early) finer_.push(kin); ask(); }")
r("  const far = c => {","  const finer_ = [], finerNow = () => { for (const kin of finer_.splice(0)) { const c = kin[0], tol = detail(k * c.P.s * 1.6); if (kin.some(q => q.state !== 3 || q.asking || !q.d || q.d.tol <= tol)) continue; for (const q of kin) q.asking = 1; run(ask1(c, tol, kin.map(q => q.part ?? -1)), () => 4e5).then(d => { kin.forEach((q, i) => { if (q.state !== 3 || q.cuts.some(p => p.d.tol === d.many[i].tol)) q.asking = 0; else toChip(q, d.many[i]); }); ask(); }, () => { for (const q of kin) q.asking = 0; }); } };\n  const far = c => {")
# levels: all indexes at once
r("  for (const l of o.levels) if (l.pack) { if (l.pack.each)","  await Promise.all(o.levels.filter(l => l.pack).map(async l => { if (l.pack.each)")
r("else Object.assign(l, await cut(l.pack)); }\n","else Object.assign(l, await cut(l.pack)); }));\n")
# places may come later
a="  if (o.places) { const p = await place0(o.places.map(q => [q[1], q[2]])); o.places.forEach((q, i) => { q.x = q.x0 = p.points[i * 2]; q.y = q.y0 = p.points[i * 2 + 1]; q.P = partOf(p.on[i]); }); settleParts(); }"
r(a,"  const seat_ = async list => { const p = await place0(list.map(q => [q[1], q[2]])); list.forEach((q, i) => { q.x = q.x0 = p.points[i * 2]; q.y = q.y0 = p.points[i * 2 + 1]; q.P = partOf(p.on[i]); }); return list; }; m.places = async list => { await seat_(list); o.places = list; settleParts(); m.relay = 1; ask(); }; // a longer list of names, later\n  if (o.places) { await seat_(o.places); settleParts(); }")
r("    if (more || moving) ask(); else last = 0; if (!act()) warmUp();\n","    if (finer_.length && !opening && spareTime) finerNow(); if (more || moving) ask(); else last = 0; if (!act()) warmUp();\n")
# the first picture goes out before its names are written: they fade in from nothing anyway, and the first word of a page is slow to draw
r("    const tw = performance.now(); if (words(dt)) more = true;","    const tw = performance.now(); if (!stood_ && ready && (shownSheet || best())) { stood_ = true; more = true; } else if (words(dt)) more = true;")
r("  let topFull = -1, SZ = null;","  let topFull = -1, SZ = null, stood_ = false;")
open(f,'w').write(s)
