# maps that work out their own colors (Gravity): a newly loaded area gets its colors in small steps while it is being sent to the graphics chip,
# not all at once in one picture. The colors are the same
import sys
d=sys.argv[1]; s=open(d).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("    lift.push({ c, n: 0, go() { gl.bindVertexArray(g.vao); gl.bindBuffer(gl.ARRAY_BUFFER, A);","""    if (own && c.state !== 3 && !L[c.level].plain) { c.pre = null; for (let a = 0; a < d.N; a += 96) lift.push({ c, n: 0, w: 4e5, go() { if (!own) return; if (!c.pre || c.pre.look !== look || c.pre.fig !== figKey) { if (a) return; c.pre = { look, fig: figKey, of: d, to: 0, q: new Array(d.N) }; } const P = c.pre; if (P.to !== a) return; const e = Math.min(d.N, a + 96), l = L[c.level]; for (let i = a; i < e; i++) P.q[i] = own({ level: l.name, id: d.ids[i], name: d.names[i], value: valueOf(l, d, i), x: d.mid[i * 3], y: d.mid[i * 3 + 1], box: d.box, i, part: c.P.i }); P.to = e; } }); }
    lift.push({ c, n: 0, go() { gl.bindVertexArray(g.vao); gl.bindBuffer(gl.ARRAY_BUFFER, A);""")
r("  const land = () => hex(S.land), paint = c => { // one color per place","  const valueOf = (l, d, i) => { if (!fig) return NaN; const v = fig.levels && !fig.levels.includes(l.name) ? NaN : fig.value(l.name, d.cols, i, d.ids[i]); return v == null ? NaN : v; };\n  const land = () => hex(S.land), paint = c => { // one color per place\n    const pre = c.pre && c.pre.look === look && c.pre.fig === figKey && c.pre.of === c.d && c.pre.to === c.d.N ? c.pre.q : null; c.pre = null;")
r("if (own) { const h = own({","if (own) { const h = pre ? pre[i] : own({")
r("room -= p.n + 2e4; }","room -= (p.w || p.n) + 2e4; }")
open(d,'w').write(s); print('px17')
