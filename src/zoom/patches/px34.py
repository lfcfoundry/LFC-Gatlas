# px34.py MAP-ZOOM.JS: a strip of a ready picture repainted while a finer level is closed no longer counts as holding that level (at rest, touch-ups wiped counties out of pictures that still claimed them; the next zoom in then showed states until a new picture came)
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("[c, c.state === 3 ? stampOf(c, p.k) : 0]); return { p, r, list,","[c, c.state === 3 ? stampOf(c, p.k) : 0]), has_ = new Set(cells.map(q => q[0])), vr_ = viewOf(p, r), gone = [...p.drawn].filter(([c, x]) => x && !L[c.level].plain && !has_.has(c) && inView(c.b, vr_)).map(q => q[0]); return { gone, p, r, list,")
r("for (const [c, turn] of j.cells) p.drawn.set(c, turn);","for (const c of j.gone) p.drawn.set(c, 0); for (const [c, turn] of j.cells) p.drawn.set(c, turn);")
open(p,'w').write(s)
# and pictures for a closer view hold the counties of that view as soon as they are loaded, also while the map itself still shows states
s=open(p).read()
r("(q.i <= first || q.open && opens(q, c, v.k * (v.lean || 1)))) l.push(c); return l; };","(q.i <= first || (q.open || q.i === first + 1 && v.k > k * 1.04 && early_(q, v)) && opens(q, c, v.k * (v.lean || 1)))) l.push(c); return l; };\n  const early_ = (q, v) => ready && !opening && !bare && q.cells.every(c => c.state === 3 && c.color || !inView(c.b, v));")
open(p,'w').write(s)
