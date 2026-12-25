# px35.py MAP-ZOOM.JS: old pictures no longer pile up stretched under a zoom in: with hatching, a fade between two ready pictures of the same level ends before the next one starts; a picture held until a level arrives is taken again every 10 percent of zoom
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("keepOld(shownSheet, false); gl.bindFramebuffer(gl.FRAMEBUFFER, onto_);","{ const g_ = melting; keepOld(shownSheet, false); if (melting && melting !== g_ && g_ && speed[2] > 0 && (g_.next || g_.l && g_.hold > 0)) melting.next = g_.next || { l: g_.l, hold: g_.hold }; if (melting && melting !== g_ && speed[2] > 0) melting.ms = clamp(Math.log(RUNG) / Math.max(1e-6, Math.abs(speed[2])) * .6, 60, 260); } gl.bindFramebuffer(gl.FRAMEBUFFER, onto_);")
r("(g.out ? 220 : speed[2] < -2e-4 ? 150 : 260)","(g.out ? 220 : g.ms ? g.ms : speed[2] < -2e-4 ? 150 : 260)")
r("const melt = dt => { const g = melting; if (!g) return false;","const melt = dt => { let g = melting; if (!g) return false; if (g.l && g.hold > 0 && k / g.v.k > 1.1 && shownSheet && shownSheet.b && !raw_was && finest(shownSheet) < g.l.i) { melting = null; keepOld(shownSheet, true); gl.bindFramebuffer(gl.FRAMEBUFFER, onto_); gl.viewport(0, 0, cv.width, cv.height); aim(view()); if (!melting) { melting = g; } else { melting.l = g.l; melting.hold = g.hold; g = melting; } }")
r("const melt = dt =>","let raw_was = false; const melt = dt =>")
r("if (melt(dt)) more = true;","raw_was = raw; if (melt(dt)) more = true;")
r("Math.abs(Math.log(b.k / shownSheet.k)) > .1 && !(melting && (melting.hold > 0 || melting.out))","Math.abs(Math.log(b.k / shownSheet.k)) > .1 && !(melting && (melting.hold > 0 && !(melting.l && finest(b) < melting.l.i) || melting.out))")
r("if (g.a <= 0 || k / g.v.k < (g.out ? 1.001 : .61)) {","if (g.next) g.next.hold -= dt; if (g.a <= 0 && g.next && g.next.hold > 0 && shownSheet && shownSheet.b && !raw_was && finest(shownSheet) < g.next.l.i) { const n = g.next; melting = null; keepOld(shownSheet, true); gl.bindFramebuffer(gl.FRAMEBUFFER, onto_); gl.viewport(0, 0, cv.width, cv.height); aim(view()); if (!melting) return false; melting.l = n.l; melting.hold = n.hold; showOld(melting); return true; } if (g.a <= 0 || k / g.v.k < (g.out ? 1.001 : .61)) {")
r("{ const g_ = melting; shownSheet ? keepOld(shownSheet, true) : giveIn(l); if","if (shownSheet && melting && melting.ms && speed[2] > 0) melting.next = { l, hold: 700 }; else { const g_ = melting; shownSheet ? keepOld(shownSheet, true) : giveIn(l); if")
r(": speed[2] < -2e-4 && finest(shownSheet) > topW && !(melting && melting.hold > 0)))",": speed[2] < -2e-4 && Math.max(shownAt, finest(shownSheet)) > topW && !(melting && melting.hold > 0) || speed[2] > 2e-4 && finest(shownSheet) < topW && !(melting && melting.l && melting.hold > 0)))")
r("if (g.next) g.next.hold -= dt;","if (g.next && (speed[2] < -2e-4 || (g.next.hold -= dt) <= 0)) g.next = null;")
open(p,'w').write(s)
