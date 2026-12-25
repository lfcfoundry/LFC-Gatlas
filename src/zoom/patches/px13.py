# a yes-or-no question about late cells no longer builds whole drawing lists (found by the drag thread): python3 px13.py web/us/map-zoom.js (after px12)
import sys
dst=sys.argv[1]; s=open(dst).read()
a="  const lateCell = (p, missing) => {"; assert s.count(a)==1
s=s.replace(a,"""  const isLate = p => { if (!p.b) return false; for (const c of cellsFor(viewOf(p, p.b))) if (c.state === 3 && stale(p.drawn.get(c), c, p.k)) { const u = c.b && turnBox(c.b, p.a); if (!u || Math.max(p.b[0], Math.floor(u[0] * p.z) - 3) < Math.min(p.b[2], Math.ceil(u[2] * p.z) + 3) && Math.max(p.b[1], Math.floor(u[1] * p.z) - 3) < Math.min(p.b[3], Math.ceil(u[3] * p.z) + 3)) return true; p.drawn.set(c, stampOf(c, p.k)); } return false; };
"""+a)
for a,b in (("&& !lateCell(main)","&& !isLate(main)"),("same(main) && lateCell(main)) return task(","same(main) && isLate(main)) return task("),("lateCell(p) ? 'late'","isLate(p) ? 'late'")):
    assert s.count(a)>=1,a; print(s.count(a)); s=s.replace(a,b)
open(dst,'w').write(s); print('px13')
