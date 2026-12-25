import sys
A=sys.argv[1] if len(sys.argv)>1 else 'in';B=sys.argv[2] if len(sys.argv)>2 else 'out';V=sys.argv[3] if len(sys.argv)>3 else '2026.12.24.1806'
Z='/united-states-map/map-zoom-%s.js'%V;s=open(A+Z).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
rep("wordBoxes() {","get calm() { return calmOn; }, set calm(v) { calmOn = v; startOver(); tags.length = 0; named.clear(); sweep = null; closeBy = null; laid = 0; laidF = ''; laidS = null; m.relay = 1; ask(); }, biggest() { const km = W / k * KM, r = []; for (const p of o.places) { if (p.off || km > o.placeSpan(p) || p[3] > 2e5 && km < 6) continue; const [X, Y] = onScreen(p.x, p.y); if (X > 0 && X < W && Y > 0 && Y < Hh) { r.push('p' + p[0] + p.x); if (r.length > 9) break; } } return r; }, tagged() { return tags.filter(t => t.s && t.a > 0).map(t => { const [X, Y] = onScreen(t.x, t.y), w = t.s.w / R, h = t.s.h / R; return [t.key, t.kind || '', +(X - w / 2).toFixed(1), +(Y - h / 2 + (t.oy || 0)).toFixed(1), Math.round(w), Math.round(h), +t.a.toFixed(3), t.x, t.y, t.big]; }); }, wordBoxes() {")
rep("  const words = dt => { const now = performance.now(),",open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'calm-layout.js')).read()+"  const words = dt => { if (calmOn) return calmWords(dt); const now = performance.now(),")
rep("sprites.clear(); ctx.clearRect(0, 0, AT, AH); penX = penY = rowH = 0; for (const t of tags) t.s = null; colorsFor(); m.relay = 1;","if (calmOn) restyle(); else { sprites.clear(); ctx.clearRect(0, 0, AT, AH); penX = penY = rowH = 0; for (const t of tags) t.s = null; } colorsFor(); m.relay = 1;")
rep('work_.words = Math.round(performance.now() - tw);','m.wordsMs = performance.now() - tw; work_.words = Math.round(m.wordsMs);')
rep('AH = fine ? 4096 : 2048','AH = 4096')
# hexagons on or off: names of the levels start over without (or with) their numbers, cities stay
rep("again() { bare = extras.some(e => e.instead);","again() { const was = bare; bare = extras.some(e => e.instead); if (was !== bare && calmOn) { for (let i = tags.length - 1; i >= 0; i--) if (tags[i].kind === 'county' || tags[i].kind === 'figure') { named.delete(tags[i].key); tags.splice(i, 1); } sweep = null; closeBy = null; laid = 0; laidF = ''; laidS = null; }")
open(B+Z,'w').write(s)
h=open(A+'/united-states-map.html').read();a="deepest: 3000,";assert h.count(a)==1
open(B+'/united-states-map.html','w').write(h.replace(a,"calm: true, "+a))
