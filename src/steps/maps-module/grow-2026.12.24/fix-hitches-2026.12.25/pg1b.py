# Styles: the tables for group borders are made ahead, in small steps, for every loaded place as soon as a style is turned on, and sent in pieces;
# before this they were all made and sent (up to 48 MB) in the one picture where a level opens. python3 pg1.py MAP-ZOOM.js
import sys
p=sys.argv[1] if len(sys.argv)<3 else f'{sys.argv[1]}/united-states-map/map-zoom-{sys.argv[2]}.js'; s=open(p).read()
def r(a,b):
  global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
i=s.index("if (d.bandSide && d.bandSide.length && !L[c.level].plain) lift.push({ c, n: 0, w: 1, go()"); j=s.index("\n",i)
s=s[:i]+"edgeJob(c, g, lift);"+s[j:]
r("  const edgesOf = c => { const g = edgesBy(c); let q; do q = g.next(); while (!q.done); return q.value; }, edgesBy",
"""  // the job that makes one place's group borders ahead of time, 2.5 ms a step
  const edgeJob = (c, g, lift) => { const d = g.d; if (g.bandJob || !d.bandSide || !d.bandSide.length || L[c.level].plain) return; g.bandJob = 1; lift.push({ c, n: 0, w: 1, go() { g.bandJob = 0; if (g.gone || !GR || !GR.themes.some(t => t.border && t.border !== 'none')) return; if (c.state !== 3 && !c.grSoon) c.gr = c.grSoon = groupsOf(c, d); if (!c.gr) return; const t = performance.now(), sent = m.edgeBytes || 0; let q, n = 0; const it = going(g); do q = it.next(); while (!q.done && performance.now() - t < 2.5 && ++n < 4 && (m.edgeBytes || 0) === sent); this.x = ((m.edgeBytes || 0) - sent) * 3; if (q.done) g.bandGoing = null; else { g.bandJob = 1; lift.unshift(this); } } }); };
  const going = c => { const own = Object.prototype.hasOwnProperty.call(c, 'bandGoing') && c.bandGoing; if (own && own.of === c.gr && own.look === look) return own.it; if (own && own.half) gl.deleteTexture(own.half); const b = c.bandGoing = { of: c.gr, look, half: null }; b.it = edgesBy(c, b); return b.it; };
  const edgesBy""")
r("edgesBy = function* (c) {","edgesBy = function* (c, b) {")
r("E.t = texture(() => { gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA32F, 2048, rows); for (let y = 0; y < rows; y += 16) gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, y, 2048, Math.min(16, rows - y), gl.RGBA, gl.FLOAT, D, y * 8192); }); return c.bandS = E; };",
"yield; const T = b.half = texture(() => gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA32F, 2048, rows)); for (let y = 0; y < rows; y += 16) { if (y) yield; gl.bindTexture(gl.TEXTURE_2D, T); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, y, 2048, Math.min(16, rows - y), gl.RGBA, gl.FLOAT, D, y * 8192); m.edgeBytes = (m.edgeBytes || 0) + Math.min(16, rows - y) * 32768; } b.half = null; E.t = T; return c.bandS = E; };")
r("c.fig = figKey; c.look = look; c.turn = ++turns;\n  };","c.fig = figKey; c.look = look; c.turn = ++turns; if (c.state === 3 && c.gr && c.cuts) for (const g of c.cuts) edgeJob(c, g, later);\n  };")
r("bandS && g.bandS.t]) t && gl.deleteTexture(t); };","bandS && g.bandS.t, g.bandGoing && g.bandGoing.half]) t && gl.deleteTexture(t); g.gone = 1; };")
r("  const bands = (o, c, v, a, px) =>","  // a table that is not there yet is made a few ms a picture; until then the place goes without its group border, and the picture is made again at rest\n  let edgeMs = 0, edgeOwed = 0; const edgesNow = c => { const g = going(c), t = performance.now(), most = moving || to || fly || glide ? 3 : 12, was = edgeMs; let q = g.next(), n = 0; const spent = () => was + Math.max(performance.now() - t, n * .4); while (!q.done && spent() < most) { q = g.next(); n++; } edgeMs = spent(); if (q.done) { c.bandGoing = null; return q.value; } edgeOwed = 1; return null; };\n  const bands = (o, c, v, a, px) =>")
r("const E = edgesOf(c);\n    if (E.t)","const E = edgesNow(c); if (!E) return;\n    if (E.t)")
r("    // heading somewhere: ease toward it","    edgeMs = 0; if (edgeOwed && !act()) { edgeOwed = 0; era++; more = true; }\n    // heading somewhere: ease toward it")
r("room -= p.w ? 5e4 + (performance.now() - tg) * 2.5e5 :","room -= p.w ? 5e4 + (p.x || 0) + (performance.now() - tg) * 2.5e5 :") # what is sent counts too: about 2 MB of tables a picture at rest, half a MB while moving, however quick the computer is
open(p,'w').write(s); print('pg1')
