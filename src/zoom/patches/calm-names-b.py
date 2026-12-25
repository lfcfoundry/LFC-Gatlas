# Water keeps its own color. python3 -I pxw.py map-zoom.js
# A strip drawn while some of the finest shapes were still missing has the bigger shape under them. Where those shapes leave a gap (a river),
# the bigger shape's color stayed after the rest had arrived. Each strip now remembers the finest level that was all there, and strips that fell short are drawn once more when everything in them is there.
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("return { gone, p, r, list, i: 0, grow: b, cells, era, tall, place }; };","return { gone, p, r, list, i: 0, grow: b, cells, era, tall, place, top: cells.some(q => !q[1] && q[0].level === topW) ? -1 : topW }; };")
r("m.strips = (m.strips || 0) + 1; j.done = 1;","{ const q = j.r.slice(); q.top = j.top; p.part = (p.part || []).filter(q => q.top >= 0 && q.top > j.top ? true : meets(q, p.b) && !holds(j.r, cutTo(q, p.b))).slice(-80); p.part.push(q); } m.strips = (m.strips || 0) + 1; j.done = 1;")
r("  const doWork = (j, n, room) => {","""  const cutTo = (a, b) => [Math.max(a[0], b[0]), Math.max(a[1], b[1]), Math.min(a[2], b[2]), Math.min(a[3], b[3])], tidy = (p, S) => { if (!p || !p.b || !p.part || topW < first + 2 || coming()) return null; const all = r => cellsFor(viewOf(p, r)).every(c => c.level !== topW || c.state === 3); p.part = p.part.filter(q => { const r = cutTo(q, p.b); return r[0] < r[2] && r[1] < r[3]; });
    for (const q of p.part) { if (q.top >= topW) continue; let r = cutTo(q, p.b); if (!all(r)) { if (!S || q.seen === S.join()) continue; r = cutTo(r, S); q.seen = S.join(); if (r[0] >= r[2] || r[1] >= r[3] || !all(r)) continue; } m.tidied = (m.tidied || 0) + 1; return task(p, r); } return null; };
  const doWork = (j, n, room) => {""")
r("const fix = finish(main); if (fix) return fix; }","const fix = finish(main); if (fix) return fix; } if (!act && !bare) { const t = tidy(main, S1); if (t) return t; }")
r("for (const p of [main, ...others]) { const t = finish(p); if (t) return t; } }","for (const p of [main, ...others]) { const t = finish(p) || p !== main && tidy(p); if (t) return t; } }")
open(p,'w').write(s)
