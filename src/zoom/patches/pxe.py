# pxe.py MAP-ZOOM.js (after pxv, pxw2): Styles. The list of borders for each group is made before a place goes on show, a few ms a picture, not in the middle of the picture that shows it first
import sys
f=sys.argv[1];s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# the same work, able to stop now and then
r("const edgesOf = c => { const d = c.d, on =","const edgesOf = c => { const g = edgesBy(c); let q; do q = g.next(); while (!q.done); return q.value; }, edgesBy = function* (c) { const d = c.d, on =")
r("const E = c.bandS = { of: c.gr, on, t: null, g: [] }, G = c.gr,","const E = { of: c.gr, on, t: null, g: [] }, G = c.gr,")
r("if (!G || !on) return E;\n","if (!G || !on) return c.bandS = E;\n")
r("if (!n) return E; const rows","if (!n) return c.bandS = E; yield; const rows")
r("for (let j = 0; j < P.length; j += 6) { const p0 = at;","for (let j = 0; j < P.length; j += 6) { if (j % 48 === 42) yield; const p0 = at;")
r("gl.RGBA, gl.FLOAT, D, y * 8192); }); return E; };","gl.RGBA, gl.FLOAT, D, y * 8192); }); return c.bandS = E; };")
# before the last step of bringing a cut in
a="    lift.push({ c, n: 0, go() { gl.bindVertexArray(g.vao);"
r(a,"""    if (d.bandSide && d.bandSide.length && !L[c.level].plain) lift.push({ c, n: 0, w: 1, go() { if (!GR || g.bandGone) return; if (c.state !== 3 && !c.grSoon) c.gr = c.grSoon = groupsOf(c, d); if (!c.gr) return; const t = performance.now(), it = g.bandGoing ||= { of: c.gr, look, it: edgesBy(g) }; if (it.of !== c.gr || it.look !== look) { g.bandGone = 1; return; } let q; do q = it.it.next(); while (!q.done && performance.now() - t < 2.5); if (!q.done) lift.unshift(this); } });
"""+a)
r("  const land = () => hex(S.land), paint = c =>","""  // which group each place is in, worked out as paint() does
  const groupsOf = (c, d) => { const l = L[c.level], n = d.N, all = n + (d.out ? d.out.N : 0), h = Math.max(1, Math.ceil(all / 256)), o = new Uint8Array(all); if (c.keep) return null; for (let i = 0; i < all; i++) { const g = i < n ? GR.of(l.name, d.cols, i) : GR.of(l.name, d.out.cols, i - n); o[i] = g >= 0 && g < 8 ? 1 << g : 0; } return o; };
  const land = () => hex(S.land), paint = c =>""")
r("c.gr[i] = px[i * 4 + 3] === 255 ? 0 : 1 << 254 - px[i * 4 + 3]; }","c.gr[i] = px[i * 4 + 3] === 255 ? 0 : 1 << 254 - px[i * 4 + 3]; const e = c.grSoon; if (e && e.length === c.gr.length && e.every((v, i) => v === c.gr[i])) c.gr = e; } c.grSoon = null;")
open(f,'w').write(s)
