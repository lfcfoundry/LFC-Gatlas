# pxm.py MAP-ZOOM.js : zooming out, a level melts into the next at an even pace (no steep middle) and over a little longer
import sys
f=sys.argv[1];s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
r("ease(g.a) * clamp((z - .6) * 5, 0, 1)","(speed[2] < -2e-4 && !g.hold ? g.a : ease(g.a)) * clamp((z - .52) * 5, 0, 1)")
r("speed[2] < -2e-4 ? 150 : 260)","speed[2] < -2e-4 ? 230 : 260)")
r("(g.out ? 1.001 : .61)","(g.out ? 1.001 : .53)")
r("nearA + Math.min(dt, 34) / 90)","nearA + Math.min(dt, 34) / 200)")
r("if (nearA > 0) { showSheet(q, ease(nearA));","if (nearA > 0) { showSheet(q, nearA);")
# Styles: patterns change with the zoom, so on the way out a change between a ready picture and live drawing melts too, also when the level stays the same (on the way in it did not help)
r("shownAt <= f || had > .85) return false;","(dressed() ? shownAt < f : shownAt <= f) || had > .85) return false;")
r("> topW && !(melting && melting.hold > 0) ||","> topW && !(melting && melting.hold > 0) || dressed() && !melting && speed[2] < -2e-4 && Math.abs(Math.log(k / shownSheet.k)) > .1 ||")
r("const kk = k / 1.4, v","const even = dressed(), kk = even ? k : k / 1.4, v")
r("v, a: 1, hold: 0, out: 1, full","v, a: 1, hold: 0, out: even ? 0 : 1, full")
open(f,'w').write(s)
