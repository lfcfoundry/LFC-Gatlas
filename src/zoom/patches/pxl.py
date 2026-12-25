# room for ground under the shapes: python3 pxl.py web/us/map-zoom.js
import sys
dst=sys.argv[1]; s=open(dst).read()
a="    for (const c of vis) if (!bare || L[c.level].plain || c.level === first) fillView(o, c, A(c), v);"
assert s.count(a)==1; s=s.replace(a,"    if (!only) for (const e of extras) if (e.under) e.under(o, v, within);\n"+a)
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# names and figures: first everything on the screen, then the room around it, so one corner of a big screen never uses up all the words
r("n = bare || quiet ? 1e3 : 0; let over = false; const put","n = bare || quiet ? 1e3 : 0; let over = false, ring = 0, most = n ? 420 : 900, PX = EX * .46, PY = EY * .46; const put")
r("w < 34 || x < cx - EX || x > cx + EX || y < cy - EY || y > cy + EY) return; const bh","w < 34 || x < cx - PX || x > cx + PX || y < cy - PY || y > cy + PY || ring && Math.abs(x - cx) <= EX * .46 && Math.abs(y - cy) <= EY * .46) return; const bh")
r("n < 420","n < most",2)
r("const list = pinnedCells(); for (const [c, inside]","const list = pinnedCells(); for (ring = 0; ring < 2; ring++) { if (ring) { PX = EX; PY = EY; most = Math.max(420, n + 200); } for (const [c, inside]")
r("x0 = (cx - EX - P.dx) / P.s, x1 = (cx + EX - P.dx) / P.s, y0 = (cy - EY - P.dy) / P.s, y1 = (cy + EY - P.dy) / P.s; for (let g","x0 = (cx - PX - P.dx) / P.s, x1 = (cx + PX - P.dx) / P.s, y0 = (cy - PY - P.dy) / P.s, y1 = (cy + PY - P.dy) / P.s; for (let g")
r("continue; put(c, i, l); } }","continue; put(c, i, l); } } }")
open(dst,'w').write(s); print('pxl')
