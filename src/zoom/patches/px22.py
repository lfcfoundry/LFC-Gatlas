# a lighter cut of every heavy area, made once when the area arrives, for pictures drawn in a quick zoom: at the scale where its level opens a line may be off by about one dot.
# Pictures at rest and in slow movement never use it. After px21: python3 px22.py web/us/map-zoom.js
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("  // a filter is a function of a place, or a plain list","""  const lighten = c => { if (pace_ > 30 || c.state !== 3 || c.thin || c.asking || !c.d || !c.cuts) return; const l = L[c.level], g = pick(c, k * c.P.s).d; c.thin = 1; if (g.ix.length < 1.5e4) return; const z = Math.max(k0, l.i > first && l.px ? l.px / size1(l, c) : 0) * c.P.s, tol = detail(z / 2.8); if (c.cuts.some(q => q.d.tol >= tol * .7)) return; run(ask1(c, tol), () => 2.5e5 + far(c), () => !c.want && !c.soon).then(d => { if (d.many) d = d.many[0]; if (c.state !== 3 || c.cuts.some(q => q.d.tol === d.tol)) return; d.light = 1; m.thins = (m.thins || 0) + 1; toChip(c, d); ask(); }, () => { c.thin = 0; }); };
  // a filter is a function of a place, or a plain list""")
r("get(c); refine(c); c.seen = now;","get(c); refine(c); lighten(c); c.seen = now;")
r("lift = c.state === 3 ? later : line0;","lift = c.state === 3 && !d.light ? later : line0;")
r("c.d = c.color = null; c.state = 0;","c.d = c.color = null; c.thin = 0; c.state = 0;")
r("if (bare && act()) hurry = 2.5;","if (act()) hurry = bare ? 2.5 : rushed();")
open(dst,'w').write(s); print('px22')
