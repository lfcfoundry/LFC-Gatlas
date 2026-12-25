# colors of places that will be needed soon are worked out a few ms a picture instead of whole areas at once in the middle of a zoom
# (Gravity after another kind of map). What is done already is used even when the area is needed before it is finished. python3 pg2.py MAP-ZOOM.js
import sys
p=sys.argv[1] if len(sys.argv)<3 else f'{sys.argv[1]}/united-states-map/map-zoom-{sys.argv[2]}.js'; s=open(p).read()
def r(a,b):
  global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("c.pre.of === c.d && c.pre.to === c.d.N ? c.pre.q : null; c.pre = null;","c.pre.of === c.d ? c.pre.q : null, made = pre ? c.pre.to : 0; c.pre = null;")
r("const h = pre ? pre[i] : own(","const h = i < made ? pre[i] : own(")
r("    const tp = performance.now(); work_.plan = Math.round(tp - t1); let paints = 2;","    const tp = performance.now(); work_.plan = Math.round(tp - t1); let paints = 2, ahead_ = 0; const colors = c => { if (!own) return true; const l = L[c.level]; let P = c.pre; if (!P || P.look !== look || P.fig !== figKey || P.of !== c.d) P = c.pre = { look, fig: figKey, of: c.d, to: 0, q: new Array(c.d.N) }; for (; P.to < c.d.N && performance.now() - tp < 3 && ahead_ < 1500; P.to++, ahead_++) P.q[P.to] = own({ level: l.name, id: c.d.ids[P.to], name: c.d.names[P.to], value: valueOf(l, c.d, P.to), x: c.d.mid[P.to * 3], y: c.d.mid[P.to * 3 + 1], box: c.d.box, i: P.to, part: c.P.i }); return P.to >= c.d.N; };")
r("{ if (paints-- > 0 || c.want) paint(c); else more = true; }","{ if (c.want) { paints--; paint(c); } else if (paints > 0 && colors(c)) { paints--; paint(c); } else more = true; }")
open(p,'w').write(s); print('pg2')
