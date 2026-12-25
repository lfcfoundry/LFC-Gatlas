# the melt on the way out uses the ready picture that was on show, and goes on from where the early fade of the next one was. Nothing is drawn again for it. After px24
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("const giveUp = l => { if (o.melt === false ||","const giveUp = l => { if (window.EVEN !== 0 && shownSheet && shownSheet.b && finest(shownSheet) >= l.i && k / shownSheet.k > .6) return; if (o.melt === false ||")
r("finest(near_) === finest(b) ? ease(nearA) : 0;","finest(near_) === finest(b) ? nearA : 0;")
r("speed[2] < -2e-4 ? 110 : 260","speed[2] < -2e-4 ? 150 : 260")
r("clamp((z - (g.out ? 1 : .72)) * 5, 0, 1)","clamp((z - (g.out ? 1 : .6)) * 5, 0, 1)")
r("(g.out ? 1.001 : .73)","(g.out ? 1.001 : .61)")
open(dst,'w').write(s); print('px25')
