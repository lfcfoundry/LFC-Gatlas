# for the version after 2031: when a zoom out draws the shapes themselves because no ready picture serves, the small areas still melt into counties, from the moment the first of them would go. After px26
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("if (window.EVEN !== 0 && shownSheet","if (window.EVEN !== 0 && sharpNow() && shownSheet")
r("if (on) l.gone = 0; else if (!l.gone) { l.gone = 1; if (act && ready) giveUp(l); } }","const out = speed[2] < -2e-4, lost = out && !!l.k_ && l.cells.some(c => c.state === 3 && (!c.b || seen(c.b)) && !opens(l, c, k) && opens(l, c, l.k_)); l.k_ = k; if (on && !out) l.gone = 0; else if ((!on || lost) && !l.gone) { if (!sharpNow()) l.gone = 1; if (act && ready) giveUp(l); } }")
# it fades evenly over the way it can last, not all at the end of it
r("ease(g.a) * clamp((z - (g.out ? 1 : .6)) * 5, 0, 1)","(g.out ? ease(Math.min(g.a, clamp(Math.log(z) / Math.log(1.4), 0, 1))) : ease(g.a) * clamp((z - .6) * 5, 0, 1))")
open(dst,'w').write(s); print('px27')
