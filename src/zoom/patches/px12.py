# what the last picture did, for the speed report: python3 px12.py web/us/map-zoom.js (after px11)
import sys
dst=sys.argv[1]; s=open(dst).read()
a="work_.js = Math.round(m.frame);"; assert s.count(a)==1; s=s.replace(a,a+" m.did = work_;")
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# under a layer that stands in for the levels, only plain land is drawn: its borders are drawn on top anyway
r("  const lines = (o, t, n, wd, c, r) => {","  let landOnly = false; const lines = (o, t, n, wd, c, r) => { if (landOnly) return;")
r("const list = scene(v, true, cellsFor(v)); soften = false;","landOnly = bare; const list = scene(v, true, cellsFor(v)); landOnly = false; soften = false;")
open(dst,'w').write(s); print('px12')
