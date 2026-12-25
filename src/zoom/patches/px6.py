import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
# loading for real connections: every waiting trip to the server counts, so whole pieces come at once, not only for files with a list
r("...(g.file.index ? { numbers: true, rush: true } : {}) })","numbers: true, rush: true })")
# a small file comes whole, in one trip
r("if (all) return all.slice(a, z); const r = await fetch(file.url, {","if (all) return all.slice(a, z); if (size && size <= 6e5) { all_ ||= fetch(file.url).then(r => r.arrayBuffer()); all = new Uint8Array(await all_); return all.slice(a, z); } const r = await fetch(file.url, {")
r("let size = file.size || b && b.size, all = null;","let size = file.size || b && b.size, all = null, all_ = null;")
open(dst,'w').write(s)
s=open(dst).read()
# a finer level comes on only once every area of it on the screen is here, and then all at once: until then the coarser map stays, whole. Never loose pieces
r("  const cellsFor = v => {","""  const onNow = l => l.i <= first || l.plain || !!l.open; let flips = 0, closed = 0; const openLevels = act => { topW = first; for (const l of L) { if (l.plain || l.i <= first) continue; const w = l.cells.filter(c => c.want); if (w.length) topW = Math.max(topW, l.i); if (!w.length) { l.open = false; continue; } const got = w.filter(c => c.state === 3).length; if (!l.open && got === w.length) { l.open = true; flips++; m.relay = 1; if (!act && ready && !opening) era++; } else if (l.open && !got) l.open = false; } };
  const cellsFor = v => {""")
r("(q.i <= first || opens(q, c, v.k))) l.push(c);","(q.i <= first || q.open && opens(q, c, v.k))) l.push(c);")
r("limit(); plan(); while (doomed.length)","limit(); plan(); if (ready) openLevels(act()); else for (const l of L) l.open = true; while (doomed.length)")
r("let any = false; if (l.plain || l.partial) return false;","let any = false; if (l.plain || l.partial || ready && !onNow(l)) return false;")
# several areas that came late are drawn in one go: one by one, each drew its neighbors again (15 seconds of drawing for one view of Atlanta)
a=s.index("  const lateCell = (p, missing) => {"); b=s.index("\n",a); one=s[a:b]
s=s[:a]+one.replace("const lateCell =","const lateOne =")+"""
  const lateCell = (p, missing) => { if (!p.b) return null; const late = []; let r = null; for (const c of cellsFor(viewOf(p, p.b))) if (c.state === 3 && (missing ? !p.drawn.get(c) : stale(p.drawn.get(c), c, p.k))) { const u = c.b && turnBox(c.b, p.a), q = u ? [Math.max(p.b[0], Math.floor(u[0] * p.z) - 3), Math.max(p.b[1], Math.floor(u[1] * p.z) - 3), Math.min(p.b[2], Math.ceil(u[2] * p.z) + 3), Math.min(p.b[3], Math.ceil(u[3] * p.z) + 3)] : p.b; if (q[0] >= q[2] || q[1] >= q[3]) continue; late.push(c); r = r ? [Math.min(r[0], q[0]), Math.min(r[1], q[1]), Math.max(r[2], q[2]), Math.max(r[3], q[3])] : q.slice(); } if (late.length < 2) return lateOne(p, missing); const t = task(p, r); t.cells = t.cells.filter(q => late.includes(q[0])); return t; };"""+s[b:]
# opening: nothing is shown until the whole coarsest map is here; the page says that it is loading
r("const HUSH = o.hush ?? 900","const HUSH = o.hush ?? 12000")
r("  m = { even:","  m = { get loading() { let left = 0, all = 0; for (const l of L) for (const c of l.cells) if (c.want) { all++; if (c.state !== 3) left++; } return { left, all, whole: ready ? whole() : !left, held: L.filter(l => !l.plain && l.i > first && !l.open && l.cells.some(c => c.want)).map(l => l.name) }; }, even:")
# is there land at this spot of the screen (0 to 1 across and down), and the empty color: for the check that no part of the map is left blank
r("  m = { get loading()","  m = { landAt(u, v) { const [x, y] = mapAt(u * W, v * Hh); return L[first].cells.some(c => c.want && find(c, x, y) >= 0); }, get background() { return hex(S.background).slice(0, 3).map(q => Math.round(q * 255)); }, get loading()")
# a level asked for whole (Gravity needs every county) goes ahead of guesses; keep() fetches one in spare time and holds on to it
r("(kin.some(q => q.want) ? 0 : 1e6) + far(c)","(kin.some(q => q.want) ? 0 : kin.some(q => q.need === 1) ? 1 : kin.some(q => q.soon) ? 1e6 : 2e6) + far(c)")
r("c.need = 0; return c.d;","c.need = l.kept ? 2 : 0; return c.d;")
r("for (const c of l.cells) { c.need = 1; get(c); } ask();","for (const c of l.cells) { c.need = 1; get(c); } l.asked = 1; ask();")
r("    async load(name) {","    keep(name) { const l = L.find(q => q.name === name); l.kept = 1; for (const c of l.cells) { c.need ||= 2; get(c); } }, async load(name) {")
r("get loading() { let left = 0, all = 0;","get loading() { let left = 0, all = 0, need = 0, of = 0; for (const l of L) if (l.cells.some(c => c.need === 1)) for (const c of l.cells) { of++; if (c.state !== 3 && c.state !== 9 && !c.d) need++; }")
r("return { left, all, whole:","return { left, all, need, of, whole:")
r("tools: { hex, texture, ask,","tools: { hex, texture, ask, again() { bare = extras.some(e => e.instead); wide = null; era++; m.relay = 1; ask(); },")
# tables and point files are asked for many small pieces that lie near each other: fetch even blocks and keep them, so most asks need no trip
r("return { size, get }; };","if (!b && !all && file.url && /\\.lfcp$/.test(file.url.split('?')[0]) && size > 6e5) { const B = 65536, kept = new Map(); let held = 0; const near = async (a, z) => { const i0 = Math.floor(a / B), i1 = Math.floor((z - 1) / B), parts = []; for (let i = i0; i <= i1; i++) { let q = kept.get(i); if (q) { kept.delete(i); kept.set(i, q); } else { let e = i; while (e < i1 && !kept.has(e + 1)) e++; const from = i * B, to = Math.min(size, (e + 1) * B), whole = get(from, to); whole.catch(() => { for (let n = i; n <= e; n++) kept.delete(n); }); for (let n = i; n <= e; n++) { kept.set(n, whole.then(d => d.subarray((n - i) * B, Math.min(d.length, (n - i + 1) * B)))); held++; } q = kept.get(i); } } for (let i = i0; i <= i1; i++) parts.push(kept.get(i)); while (held > 256 && kept.size > parts.length) { kept.delete(kept.keys().next().value); held--; } const got = await Promise.all(parts), out = new Uint8Array(z - a); got.forEach((d, n) => { const from = (i0 + n) * B, s0 = Math.max(a, from), s1 = Math.min(z, from + d.length); if (s1 > s0) out.set(d.subarray(s0 - from, s1 - from), s0 - a); }); return out; }; return { size, get: near }; } return { size, get }; };")
# Chromium lets only one piece of a file through at a time when its own store is involved, however many helpers ask: pieces go around that store
r("headers: { range: `bytes=${a}-${z - 1}` } })","headers: { range: `bytes=${a}-${z - 1}` }, cache: 'no-store' })")
# a view is whole only when the finest level it should show is on
r("whole = () => { if (bare) return !coming();","whole = () => { if (bare) return !coming(); if (L.some(l => !onNow(l) && l.cells.some(c => c.want))) return false;")
# zooming out fast, names that lost their room go at once: fading, they piled up on each other
r("laidV = sideV; laidK = k;","const out = laidK / k; laidV = sideV; laidK = k;")
r("for (const t of tags) if (!keep.has(t.key)) t.on = false; };","for (const t of tags) if (!keep.has(t.key)) { t.on = false; if (out > 1.3) t.a = 0; else if (out > 1.08) t.a *= .5; } };")
# a jump down to blocks: the finest level first, and only then the levels in between, which give borders and names. Nobody waits for those
r("const onNow = l =>","let topW = first; const over = l => !l.plain && L.some(q => q.i > l.i && !q.plain && q.open && q.cells.some(c => c.want)), order = c => { const i = c.level, top = topW; return i <= first || top < first + 3 || i === top ? 0 : 3e5 - i * 1e3; }; const onNow = l =>")
r("(kin.some(q => q.want) ? 0 :","(kin.some(q => q.want) ? order(kin[0]) :")
r("const coming = () => L.some(l => l.cells","const coming = () => L.some(l => !over(l) && l.cells")
r("if (L.some(l => !onNow(l) && l.cells","if (L.some(l => !onNow(l) && !over(l) && l.cells")
r("for (const l of L) for (const c of l.cells) if (c.want) { all++;","for (const l of L) if (!over(l)) for (const c of l.cells) if (c.want) { all++;")
r("held: L.filter(l => !l.plain && l.i > first && !l.open","held: L.filter(l => !l.plain && l.i > first && !l.open && !over(l)")
# guesses never take the last free helper: a jump to a new place must not wait for them
r("const j = line.shift(); if (j.gone && j.gone())","if (line[0].rank() >= 2e5 && !(line[0].gone && line[0].gone()) && crew.length > 2 && crew.reduce((n, q) => n + (q.busy ? 1 : 0), 0) >= crew.length - 1) return; const j = line.shift(); if (j.gone && j.gone())")
open(dst,'w').write(s)
