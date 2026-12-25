# graphics memory has a limit: a phone that runs out of it drops pictures, and the map shows holes. python3 px9.py web/us/map-zoom.js
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# what each cut of an area weighs, and a limit for all of them together
r("const A = store(gl.ARRAY_BUFFER, d.xy),","g.bytes = d.xy.byteLength + d.fid.byteLength + d.ix.byteLength + d.inner.byteLength + d.edge.byteLength; const A = store(gl.ARRAY_BUFFER, d.xy),")
i=s.index("    const on = []; for (const l of L) for (const c of l.cells) if (c.state === 3) on.push(c); if (on.length > (o.keep || 90))"); j=s.index("\n",i)
assert s[i:j].rstrip().endswith("c.free(); } }"),s[i:j][-80:]
s=s[:i]+"""    const on = [], shapeRoom = shapes_(); let held = 0; const heft = c => { let n = 0; for (const q of c.cuts) n += q.bytes * (q.bandT ? 1.3 : 1); return n; }; for (const l of L) for (const c of l.all) if (c.state === 3) { c.heft = heft(c); held += c.heft; on.push(c); } if (m) m.shapes = held;
    if (held > shapeRoom || on.length > (o.keep || 90)) { on.sort((a, b) => a.seen - b.seen); let n = on.length; const gone = g => { doomed.push(g.drop); held -= g.bytes; m.thin = (m.thin || 0) + 1; job = null; };
      for (const c of on) if (!c.want && !c.need && c.level > first && now - c.seen > (held > shapeRoom * 1.5 ? 300 : 2500) && (held > shapeRoom || n > (o.keep || 90)) && !(c.soon && held < shapeRoom * 1.5)) { held -= c.heft; n--; if (job && job.cells.some(q => q[0] === c)) job = null; c.free(); m.freed = (m.freed || 0) + 1; }
      /* still too much: areas keep the cut in use and the finest one, which answers questions, and let the others go */
      if (held > shapeRoom && now - thinned > 500) { thinned = now; for (const c of on) if (c.state === 3 && c.cuts.length > 2 && !c.asking) { const g = pick(c, k * c.P.s); for (const q of c.cuts.slice(1)) if (q !== g) { c.cuts.splice(c.cuts.indexOf(q), 1); gone(q); } } } }"""+s[j:]
r("  let topW = first;","  let roomy = 1; const shapes_ = () => Math.max(3e7, (o.shapeBytes || (Q() >= 1.5 ? 9e7 : 1.6e8)) * roomy), sheets_ = () => (o.sheetBytes || (Q() >= 1.5 ? 9.5e7 : 1.5e8)) * roomy; let thinned = 0, refused = 0; let topW = first;")
r("Math.floor((o.sheetBytes || 15e7) / (a * b * 4)), 5, 9)","Math.floor(sheets_() / (a * b * 4)), refused ? 3 : 4, 9)")
r("spare.length < 2 ?","spare.length < (Q() >= 1.5 ? 1 : 2) ?",s.count("spare.length < 2 ?"))
# the graphics side says no: hold less from now on, and draw again
r("p.f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, p.f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, p.t, 0); }\n","p.f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, p.f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, p.t, 0); if (gl.getError() === gl.OUT_OF_MEMORY) tighten(); }\n")
r("  const burn = p =>","  const tighten = () => { m.refused = ++refused; roomy *= .65; while (spare.length) burn(spare.pop()); setTimeout(() => { for (const p of sheets.filter(p => p !== main && p !== shownSheet && p !== wide)) retire(p); era++; ask(); }, 0); };\n  const burn = p =>")
r("c.state = 3; c.when = performance.now();","if (!moving && refused < 6 && gl.getError() === gl.OUT_OF_MEMORY) { c.free(); tighten(); return; } c.state = 3; c.when = performance.now();")
# older pictures go at once, not one per frame
r("if (sheets.length > most()) { const d = p =>","for (let turn_ = 0; turn_ < 4 && sheets.length > most(); turn_++) { const d = p =>")
r("if (d(w) >= 0) retire(w); }","if (d(w) < 0) break; retire(w); }")
# after a jump, never show the old picture blown up: draw the place for real at once
r("&& (sheets.some(p => p.era === era) || !shownSheet))","&& (sheets.some(p => p.era === era) || !shownSheet || blown()))")
r("  const best = () =>","  const blown = () => { const p = best(); return !!p && (k / p.k > 1.6 || !holds(p.b, rectOf(view(), p.k, p.a), 2)); };\n  const best = () =>")
# a much smaller old picture is not faded out: blown up under the new one it showed thick, jagged borders
r("if (!all(fading) && all(shownSheet)) blend = 1;","if ((!all(fading) || k / fading.k > 1.5) && all(shownSheet)) blend = 1;")
# zooming out, names are sorted again as soon as they crowd, and the ones without room leave at once
r("if (now - laid > (moving || to || fly || glide ? 140 : 0))","if (now - laid > (moving || to || fly || glide ? 140 : 0) || laidK / k > 1.15)")
r("if (out > 1.3) t.a = 0;","if (out > 1.12) t.a = 0;")
# guesses are fetched only while there is room for them: otherwise they are thrown out and fetched again, over and over
r("{ c.soon = 1; get(c); } else c.soon = 0;","{ c.soon = 1; if (c.state || (m && m.shapes || 0) < shapes_() * .8) get(c); } else c.soon = 0;")
open(dst,'w').write(s)
