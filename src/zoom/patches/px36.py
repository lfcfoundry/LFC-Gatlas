# px36.py MAP-ZOOM.JS: zooming out, live drawing never brings back a level that has already faded out, and going from live drawing to a ready picture without the finer level fades
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("const list = scene(v, true, cellsFor(v)); landOnly = false;","const top_ = act() && speed[2] < -2e-4 && shownAt >= first ? shownAt : 99, list = scene(v, true, cellsFor(v).filter(c => L[c.level].plain || c.level <= top_)); landOnly = false; topRaw_ = top_;")
r("nearer(dt, true); shownAt = topAt[0] === last ? topAt[1] : topW;","nearer(dt, true); shownAt = Math.min(topRaw_, topAt[0] === last ? topAt[1] : topW); if (near_ && nearA > .95 && finest(near_) < shownAt) shownAt = finest(near_);")
r("  const giveIn = l => {","""  let topRaw_ = 99; const outOfRaw = b => { const v = view(), f = finest(b), had = near_ && finest(near_) <= f ? nearA : 0; if (o.melt === false || (lag_ > .3 || pace_ > 30) || bare || fly || !act_() || speed[2] > -2e-4 || shownAt <= f || had > .85) return false; const list = L.flatMap(q => q.plain || q.i <= shownAt ? q.cells.filter(c => c.state === 3 && c.P !== lifted && inView(c.b, v)) : []); if (!list.some(c => c.level === shownAt)) return false; const q = room_(melting ? 1 - melting.i : 0); gl.bindFramebuffer(gl.FRAMEBUFFER, q.f); gl.viewport(0, 0, cv.width, cv.height); aim(v); begin(); soften = true; const work = scene(v, true, list); soften = false; for (const w of work) w[1](); if (melting) showOld(melting); melting = { i: old.indexOf(q), v, a: 1 - had, hold: 0, full: [-.2, -.2, 1.2, 1.2] }; near_ = null; nearA = 0; m.outOfRaw = (m.outOfRaw || 0) + 1; return true; };
  const giveIn = l => {""")
r("if (b && b !== shownSheet) { if (shownSheet","if (b && b !== shownSheet) { if (!shownSheet && raw_was && outOfRaw(b)) { gl.bindFramebuffer(gl.FRAMEBUFFER, onto_); gl.viewport(0, 0, cv.width, cv.height); aim(view()); begin(); } else if (shownSheet")
open(p,'w').write(s)
