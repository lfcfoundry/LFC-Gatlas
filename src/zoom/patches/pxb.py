# Census blocks: pieces next to each other are read together. python3 pxb.py map-zoom.js [parts to leave out, e.g. nohold]
import sys
p=sys.argv[1];off=sys.argv[2:];s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# --- helper: one reading serves many cells
r("mine = new Uint8Array(W); for (let b = 0; b < v.groups.id.length; b++) if (v.groups.asked[b]) mine.fill(1, v.groups.start[b], v.groups.start[b + 1]);",
  "piece = set => { const mine = new Uint8Array(W); for (let b = 0; b < v.groups.id.length; b++) if (set ? set.has(v.groups.id[b]) : v.groups.asked[b]) mine.fill(1, v.groups.start[b], v.groups.start[b + 1]);")
r("return { all, arcs, order, of, upper, side: v.side, W, value, ms: [c1 - c0, c2 - c1, c3 - c2, performance.now() - c3] }; };",
  "return { all, arcs, order, of, upper, side: v.side, W, value, ms: [c1 - c0, c2 - c1, c3 - c2, performance.now() - c3] }; }; return g.bundle ? { piece } : piece(null); };")
# only the neighbors that touch a border of this cell bring their facts along
r("for (let i = 0; i < K.W; i++) if (seat[i] < 0) seat[i] = N + outs.push(i) - 1; }",
  "for (const i of K.order) for (let j = i * 2; j < i * 2 + 2; j++) { const w = K.side[j]; if (w >= 0 && seat[w] < 0) seat[w] = N + outs.push(w) - 1; } }")
r("    if (!e.data.split) { const r = await make(K);",
  "    if (geo && geo.bundle) { const sets = []; for (const q of geo.bundle) { const U = K.piece(new Set(q.groups)), many = []; for (const p of q.split) { const alone = q.split.length === 1 && U.all.every(g => g.part === p); many.push(await make(alone ? U : { ...U, all: U.all.filter(g => g.part === p), order: U.order.filter((_, i) => U.of[i] === p) })); } sets.push(many); } return postMessage({ id, sets }, [...new Set(sets.flat().flatMap(loads))]); }\n    if (!e.data.split) { const r = await make(K);")
# --- page: when a helper is free it takes a fair share of the pieces that are next to each other in one file
r("groups: c.groups, upper: l.pack.upper }, cols: l.cols || {}, skip: l.skip, tol, split, lv: c.level }",
  "groups: c.groups, upper: l.pack.upper }, cols: l.cols || {}, skip: l.skip, tol, split, lv: c.level, places: c.places, mate: l.pack.each ? c.level + ' ' + (c.pack || l.pack).file + ' ' + tol : '' }")
r("const id = nextJob++; jobs.set(id, j); w.busy = 1; w.postMessage({ id, ...j.job }); } };",
  "const id = nextJob++, team = mates(j, r); w.busy = 1; if (team) { jobs.set(id, { yes: d => team.forEach((q, i) => q.yes({ many: d.sets[i] })), no: e => team.forEach(q => q.no(e)) }); w.postMessage({ id, ...j.job, geo: { ...j.job.geo, groups: team.flatMap(q => q.job.geo.groups), bundle: team.map(q => ({ groups: q.job.geo.groups, split: q.job.split })) } }); } else { jobs.set(id, j); w.postMessage({ id, ...j.job }); } } };\n"
  "  const mates = (j, r) => { if (!j.job.mate) return null; const near = q => q.job.mate && Math.floor(q.rank() / 1e5) === Math.floor(r / 1e5), list = line.filter(near), same = list.filter(q => q.job.mate === j.job.mate); if (!same.length) return null; const free = 1 + crew.reduce((n, q) => n + (q.busy ? 0 : 1), 0), share = clamp(list.reduce((n, q) => n + q.job.places, j.job.places) / free * .6, 800, r < 1e5 ? 5000 : 3000); same.push(j); same.sort((a, b) => a.job.geo.groups[0] - b.job.geo.groups[0]);\n"
  "    let a = same.indexOf(j), b = a + 1, n = j.job.places; while (n < share && (a > 0 || b < same.length)) { const up = a > 0 && (b >= same.length || j.job.geo.groups[0] - same[a - 1].job.geo.groups[0] < same[b].job.geo.groups[0] - j.job.geo.groups[0]), q = up ? same[a - 1] : same[b]; if (n + q.job.places > share * 1.25) break; n += q.job.places; up ? a-- : b++; } const team = same.slice(a, b); if (team.length < 2) return null; line = line.filter(q => !team.includes(q)); return team; };")
# --- after a jump: first everything the screen needs, then the levels above it
if 'nohold' not in off:
    a="wait_ = () => opening &&";i=s.index(a);e=s.index(';',i)
    s=s[:i]+"let restedAt_ = 0; const doorOf = () => { let v = -1; for (const l of L) for (const c of l.cells) if (c.door && c.want && c.state === 1 && l.i > v) v = l.i; return v; }; wait_ = () => { if (opening) return "+s[i+len("wait_ = () => "):e]+"; const by_ = L[topW] && topW > first && L[topW].pack && L[topW].pack.each, now_ = performance.now(); /* a drag over blocks: the levels above can wait until it ends, four seconds at most */ if (by_ && moving && !to && !fly && Math.abs(speed[2]) < 2e-4) { if (now_ - (dragAt_ ||= now_) < 4000) { dragT_ ||= setTimeout(() => { dragT_ = 0; pump(); }, 250); return j => !!j.job.geo && (j.job.lv < topW || j.rank() >= 2e5 && j.rank() < 1e6); } } else dragAt_ = 0; const v_ = moving || to || fly || glide ? -1 : doorOf(), v = v_ >= 0 || !(moving || to || fly || glide) && topW > first && L[topW] && L[topW].pack && L[topW].pack.each && !whole() ? v_ : -2; /* only when the level that loads state by state is the one on the screen */ if (v === -2 || performance.now() - (restedAt_ ||= performance.now()) > 2500) return null; heldBack_ = 1; return j => !!j.job.geo && (v > j.job.lv || j.rank() >= 1e5); }; let heldBack_ = 0, dragT_ = 0, dragAt_ = 0"+s[e:]
    r("    raw_was = raw; if (melt(dt)) more = true;","    if (moving || to || fly || glide || whole()) { restedAt_ = 0; if (heldBack_) { heldBack_ = 0; setTimeout(pump); } } else if (heldBack_) { if (performance.now() - restedAt_ > 2500) { heldBack_ = 0; setTimeout(pump); } else more = true; } raw_was = raw; if (melt(dt)) more = true;")
# pieces of one jump are all lined up before the first helper starts, so neighbors go together
r("new Promise((yes, no) => { line.push({ job, rank, gone, yes, no }); pump(); })", "new Promise((yes, no) => { line.push({ job, rank, gone, yes, no }); if (!job.mate) pump(); else soon_ ||= setTimeout(() => { soon_ = 0; pump(); }); })")
r("  const mates = (j, r) =>", "  let soon_ = 0; const mates = (j, r) =>")
s=s.replace("v > j.job.lv ||","v >= j.job.lv ||")
if 'direct' in off: r("const packJob = q => ({ file: { name: q.file, share: 1,","const packJob = q => ({ file: { name: q.file, share: q.places === 1000 || q.places === 500 ? 0 : 1,")
# pieces to load are smaller than the pieces that set how strong the borders look: small ones keep the measure of the big one, so the picture stays the same
r("    for (const g of list) { const kin = g.on.map(", "    if (pack.piece) for (const g of list.splice(0)) { if (g.on.length > 1 || g.places <= pack.piece) { list.push(g); continue; } const big = { box: g.box, places: g.places }; let s = null; for (const i of g.groups) { const b = [0, 1, 2, 3].map(j => B[i * 4 + j] / 1e6), c = q.start[i + 1] - q.start[i]; if (s && s.places + c <= pack.piece) { s.groups.push(i); s.box = [Math.min(s.box[0], b[0]), Math.min(s.box[1], b[1]), Math.max(s.box[2], b[2]), Math.max(s.box[3], b[3])]; s.places += c; } else list.push(s = { groups: [i], box: b, places: c, on: g.on, big }); } }\n    for (const g of list) { const kin = g.on.map(")
r("= { groups: g.groups, places: g.places, part: p,", "= { groups: g.groups, places: g.places, big: g.big, part: p,")
r("const list = [], back = []; for (const c of of) if (c.box) {", "const list = [], back = []; for (const c of [...new Set(of.map(c => c.big).filter(b => b && !b.typical)), ...of]) if (c.box) {")
r("c.b0 = B; c.b = worldBox(c.P, B); if (c.groups) c.typical =", "if (!c.P) { c.typical = Math.sqrt((B[2] - B[0]) * (B[3] - B[1]) / c.places) * .8; return; } c.b0 = B; c.b = worldBox(c.P, B); if (c.groups) c.typical = c.big ? c.big.typical :")
# the surroundings of a close-up over blocks come before the levels above it, so a drag finds them ready
r("kin.some(q => q.soon) ? 1e6 : 2e6)", "kin.some(q => q.soon) ? (c.pack && c.level === topW && L[topW].pack.each && c.b && seen(c.b, .6) ? 1e5 : 1e6) : 2e6)")
open(p,'w').write(s)
# and they come one at a time, so a drag that starts meanwhile has at most one of them in its way
s=open(p).read()
r("if (r >= 2e5 && crew.length > 2 &&", "if (r >= 2e5 && r < 1e6 && !!line[b].job.geo && line[b].job.lv < topW && L[topW].pack && L[topW].pack.each && !moving && !to && !fly && !glide && crew.some(q => q.busy && q.above)) return; if (r >= 2e5 && crew.length > 2 &&")
r("w.busy = 1; if (team)", "w.busy = 1; w.above = !!j.job.geo && j.job.lv < topW; if (team)")
open(p,'w').write(s)
# borders asked for in a close-up and still waiting when the map has zoomed out are dropped and asked for again, as fine as the view needs
s=open(p).read()
r("run(ask1(c, detail(extra ? z / 12 : z * (t > w ? 2 : 1))), () => 5e5 + far(c), () => !c.want)", "const fine = detail(extra ? z / 12 : z * (t > w ? 2 : 1)); run(ask1(c, fine), () => 5e5 + far(c), () => !c.want || wish(k * c.P.s) > fine * 8)")
r("() => !kin.some(q => q.want || q.soon || q.need))", "() => !kin.some(q => q.want || q.soon || q.need) || !c.asked_ && c.level > 0 && wish(k * c.P.s) > detail(k_ * c.P.s * 2.6) * 8)")
r("for (const q of kin) { q.state = 1; q.asked = t; } run(", "const k_ = k; for (const q of kin) { q.state = 1; q.asked = t; } run(")
s=s.replace("!c.asked_ && c.level > 0 && ","")
open(p,'w').write(s)
# a jump asks for the list of blocks at its landing place before anything else, not after the first picture there
s=open(p).read()
r("if (ms === 0) { k = h.k;", "{ const a = W / 2 / h.k, b = Hh / 2 / h.k; for (const l of L) if (l.pack && l.pack.each && allowed(l.i)) for (const c of l.cells) if (c.door && !c.state && c.P.on && c.b && c.b[0] < h.x + a && c.b[2] > h.x - a && c.b[1] < h.y + b && c.b[3] > h.y - b && opens(l, c, h.k)) { c.want = 1; enter(c); } } if (ms === 0) { k = h.k;")
# while the screen is still filling, two helpers at most look after its surroundings
r("return j => !!j.job.geo && (v > j.job.lv" if "return j => !!j.job.geo && (v > j.job.lv" in s else "return j => !!j.job.geo && (v >= j.job.lv", "const near_ = crew.filter(q => q.busy && q.above).length > 1; return j => !!j.job.geo && (v >= j.job.lv")
r("|| j.rank() >= 1e5); }; let heldBack_", "|| j.rank() >= 2e5 || near_ && j.rank() >= 1e5); }; let heldBack_")
r("w.above = !!j.job.geo && j.job.lv < topW;", "w.above = !!j.job.geo && (j.job.lv < topW || r >= 1e5);")
open(p,'w').write(s)
# the level right above the blocks is what a zoom out shows next: it comes before the surroundings, two at a time, and also during a drag
s=open(p).read()
r("|| i === top ? 0 : 3e5 - i * 1e3;", "|| i === top ? 0 : i === top - 1 && L[top].pack && L[top].pack.each ? 9e4 : 3e5 - i * 1e3;")
r("return j => !!j.job.geo && (j.job.lv < topW ||", "return j => !!j.job.geo && (j.job.lv < topW - 1 ||")
r("w.above = !!j.job.geo && (j.job.lv < topW || r >= 1e5);", "w.above = !!j.job.geo && (j.job.lv < topW - 1 || r >= 1e5);")
open(p,'w').write(s)
# tracts too; but nothing above the blocks starts before the screen itself is whole
s=open(p).read()
r("i === top - 1 && L[top].pack && L[top].pack.each ? 9e4","i >= top - 2 && L[top].pack && L[top].pack.each ? 9e4 + (top - i)")
r("(j.job.lv < topW - 1 || j.rank() >= 2e5","(j.job.lv < topW - 2 || j.rank() >= 2e5")
r("(j.job.lv < topW - 1 || r >= 1e5)","(j.job.lv < topW - 2 || r >= 1e5)")
r("|| j.rank() >= 2e5 || near_ && j.rank() >= 1e5)","|| j.job.lv < topW || j.rank() >= 2e5 || near_ && j.rank() >= 1e5)")
open(p,'w').write(s)
# two at a time, so a new jump always finds free helpers
s=open(p).read()
r("if (v === -2 || performance.now() - (restedAt_ ||= performance.now()) > 2500) return null;", "if (v === -2 || performance.now() - (restedAt_ ||= performance.now()) > 2500) return by_ && crew.filter(q => q.busy && q.next).length > 1 ? j => { const r = j.rank(); return r >= 9e4 && r < 1e5; } : null;")
r("w.busy = 1; w.above =", "w.busy = 1; w.next = r >= 9e4 && r < 1e5; w.above =")
open(p,'w').write(s)
# during a drag they wait after all: loading them cost a fifth of the drag's FPS
s=open(p).read()
r("(j.job.lv < topW - 2 || j.rank() >= 2e5", "(j.job.lv < topW || j.rank() >= 2e5")
open(p,'w').write(s)
# tracts first: a few pieces cover a wide area, so a quick zoom out always has something finer than counties. During a drag one such job at a time
s=open(p).read()
r("9e4 + (top - i)", "9e4 + (i - top + 2) * 10")
r("return j => !!j.job.geo && (j.job.lv < topW || j.rank() >= 2e5", "const one_ = crew.some(q => q.busy && q.next); return j => !!j.job.geo && (j.job.lv < (one_ ? topW : topW - 2) || j.rank() >= 2e5")
open(p,'w').write(s)
# smaller runs of shapes and lines: a narrow strip of the map no longer draws far-away shapes that happen to share a run. And a strip that cannot wait is made wider, so fewer are needed
s=open(p).read()
r("i + 1] - s <= 3072","i + 1] - s <= 512")
r("i += 2048) { const e = Math.min(a.length, i + 2048)","i += 512) { const e = Math.min(a.length, i + 512)")
r("const lead = Math.min(48, Math.abs(speed[s & 1]) * 24) | 0","const lead = Math.min(160, Math.abs(speed[s & 1]) * 80) | 0")
open(p,'w').write(s)
