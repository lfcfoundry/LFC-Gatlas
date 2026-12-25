# melts between levels: only the next picture made for this way out may fade in early (never an older one from the way in), and melts rest only when pictures really come late,
# not when the graphics side reports late (an empty page does that too). After pxo: python3 px24.py web/us/map-zoom.js
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("sheets.push(q); soften = o.rough !== false; wider = 1.1; hurry = rushed();","sheets.push(q); q.trip = inn ? trip_ : -trip_; soften = o.rough !== false; wider = 1.1; hurry = rushed();")
r("  let pace_ = 17;","  let trip_ = 1, inward_ = 0; // one number for each way in or out\n  let pace_ = 17;")
r("  const ladder = () => { const s = speed[2];","  const ladder = () => { if (Math.sign(speed[2]) !== inward_) { inward_ = Math.sign(speed[2]); trip_++; } const s = speed[2];")
r("if (p.b && p !== shownSheet && p.era === era && p.k <","if (p.b && p !== shownSheet && (window.EVEN === 0 || p.trip === -trip_) && p.era === era && p.k <")
s=s.replace("behind > .12","lag_ > .3")
r("m.behind = behind;","m.behind = behind;")
r("dt = Math.min(50, gap);","dt = Math.min(50, gap); if (gap < 300) lag_ += ((gap > 30 ? 1 : 0) - lag_) * .1;")
r("  let behind = 0,","  let lag_ = 0, behind = 0,")
s=s.replace("lag_ > .3","(lag_ > .3 || pace_ > 30)")
open(dst,'w').write(s); print('px24')
