# names and figures of the old kind of map leave when a layer comes or goes, also for Gravity (it keeps the shapes, so nothing was cleared); a place that is not a number is ignored. python3 px44.py MAP-ZOOM.js
import sys,re
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("again() { const was = bare; bare = extras.some(e => e.instead); if (was !== bare && calmOn) {","again() { const was = bare_; bare = extras.some(e => e.instead); bare_ = bare + ' ' + extras.some(e => e.quiet); if (was !== bare_ && calmOn) {")
r("let idle_ = 0;","let bare_ = 'false false'; let idle_ = 0;")
r("at(q) { if (q) { to = fly","at(q) { if (q && !(q.k > 0 && isFinite(q.k + q.x + q.y))) return m; if (q) { to = fly")
for a in ("add(x) {","remove(x) {"):
    i=s.index(a); j=s.index("bare = extras.some(e => e.instead);",i); assert j-i<400,(a,j-i)
    s=s[:j]+"this.tools.again();"+s[j+len("bare = extras.some(e => e.instead);"):]
open(p,'w').write(s); print('px44')
