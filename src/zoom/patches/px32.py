# px32.py MAP-ZOOM.JS: on the way out, a ready picture that will mostly be seen where small areas are already gone is made without them, so it is light, on time, and can fade in early
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("(q.i <= first || q.open && opens(q, c, v.k))) l.push(c)","(q.i <= first || q.open && opens(q, c, v.k * (v.lean || 1)))) l.push(c)")
import re
m=re.search(r"viewOf = \(p, ([a-z]+)\) => ",s); assert m
s=s.replace(m.group(0),"viewOf = (p, r_) => { const v = viewOf_(p, r_); if (p.lean) v.lean = p.lean; return v; }, viewOf_ = (p, "+m.group(1)+") => ",1)
r("sheets.push(q); q.trip = inn ? trip_ : -trip_;","sheets.push(q); q.trip = inn ? trip_ : -trip_; q.lean = inn ? 0 : LEAN;")
r("  const ladder = () => {","  const LEAN = .8; const ladder = () => {")
# once it has begun to fade in, it may take over by itself, with no live drawing in between
r("const back_ = p => { if (","const back_ = p => { if (p && p.lean && p === near_ && nearA > .1 || ") if s.count("const back_ = p => { if (") else r(", back_ = p => { if (",", back_ = p => { if (p && p.lean && p === near_ && nearA > .1 || ")
open(p,'w').write(s)
