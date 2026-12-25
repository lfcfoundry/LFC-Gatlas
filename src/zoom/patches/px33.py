# px33.py MAP-ZOOM.JS: a quick zoom in over a place already loaded: when small areas open while the map is drawn live, the picture without them melts out over them (before: all at once in one picture)
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("if (act && ready && !opening && shownSheet) keepOld(shownSheet, true);","if (act && ready && !opening) shownSheet ? keepOld(shownSheet, true) : giveIn(l);")
r("  const giveUp = l => {","""  const giveIn = l => { if (o.melt === false || (lag_ > .3 || pace_ > 30) || bare || fly || !act_() || speed[2] < 2e-4 || !L.some(q => q.i === l.i - 1 && q.i > 0 && q.open)) return; const v = view(), list = L.flatMap(q => q.plain || q.i <= first || q.i < l.i && q.open ? q.cells.filter(c => c.state === 3 && c.P !== lifted && inView(c.b, v)) : []), q = room_(melting ? 1 - melting.i : 0); gl.bindFramebuffer(gl.FRAMEBUFFER, q.f); gl.viewport(0, 0, cv.width, cv.height); aim(v); begin(); soften = true; const work = scene(v, true, list); soften = false; for (const w of work) w[1](); if (melting) showOld(melting); melting = { i: old.indexOf(q), v, a: 1, hold: 0, full: [-.2, -.2, 1.2, 1.2] }; gl.bindFramebuffer(gl.FRAMEBUFFER, null); aim(view()); m.givenIn = (m.givenIn || 0) + 1; };
  const giveUp = l => {""")
open(p,'w').write(s)
# the old picture is held only until the ready picture has the level that just opened; not for any other lateness (states stayed on top of ready counties for 0.7 s over Denver)
s=open(p).read()
r("if (act && ready && !opening) shownSheet ? keepOld(shownSheet, true) : giveIn(l);","if (act && ready && !opening) { const g_ = melting; shownSheet ? keepOld(shownSheet, true) : giveIn(l); if (melting && melting !== g_) melting.l = l; }")
r("if (g.hold > 0 && shownSheet && isLate(shownSheet))","if (g.hold > 0 && shownSheet && (g.l ? g.l.cells.some(c => c.want && c.state === 3 && inView(c.b, view()) && !shownSheet.drawn.get(c)) : isLate(shownSheet)))")
open(p,'w').write(s)
