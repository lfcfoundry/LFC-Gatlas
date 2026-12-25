import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
# in a very fast zoom a picture is on screen for a moment only: draw it with the next coarser shapes. The drawn detail is written down, so it is redrawn finely as soon as the zoom slows
r("const pick = (c, z) => { const l = c.cuts, w = wish(z) * 1.001;","let hurry = 1; const rushed = () => Math.abs(speed[2]) > 1.2e-3 && !to && !fly ? m.hurry : 1;\n  const pick = (c, z) => { const l = c.cuts, w = wish(z) * 1.001 * hurry;")
r("wider = 1.1; const t = task(p, b, b); soften = false; wider = 1;","wider = 1.1; hurry = rushed(); const t = task(p, b, b); soften = false; wider = 1; hurry = 1;")
r("wider = 1 + (by - 1) * .6; const t = task(p, b, b); soften = false; wider = 1;","wider = 1 + (by - 1) * .6; hurry = rushed(); const t = task(p, b, b); soften = false; wider = 1; hurry = 1; if (m.pics) m.pics.push(t);")
r("  m = { files:","  m = { hurry: o.hurry ?? 4, files:")
# a heavy place seen up close also gets one much lighter copy, made in the background, so zooming back out does not drag every fine corner along
r("if (t < w && pick(c, z).d.ix.length < 6e4) return; c.asking = 1; run(ask1(c, detail(z * (t > w ? 2 : 1))),","const extra = t <= w && t > w / 5; if (t < w && !extra && pick(c, z).d.ix.length < 6e4) return; c.asking = 1; if (extra) c.light = 1; run(ask1(c, detail(extra ? z / 12 : z * (t > w ? 2 : 1))),")
r("if (t <= w && t > w / 5) return; const extra","if (t <= w && t > w / 5 && !(m.light && !c.light && c.d.ix.length > 2e4 && !c.cuts.some(q => q.d.tol > w * 6) && z > k0 * 2)) return; const extra")
r("d.tol < wish(k * later[0].c.P.s) * 2.5 ? null","d.tol < wish(k * later[0].c.P.s) * 2.5 && !(m.light && pick(later[0].c, k * later[0].c.P.s).d.tol * 8 < wish(k * later[0].c.P.s)) ? null")
r("m = { hurry:","m = { light: o.light ?? 1, hurry:")
open(dst,'w').write(s)
s=open(dst).read()
# neighbors switch together: a level opens for the whole screen once the middling place on it is wide enough, not bundle by bundle
r("let least = -1; const opens = (l, c, z) =>","let least = -1; const size1 = (l, c) => (c.typical || l.typical || 1) * c.P.s, together = l => { const q = l.cells.filter(c => c.b && c.P.i === -1 && seen(c.b)); if (!q.length) return 0; let n = 0, a = 0; const T = q.map(c => [size1(l, c), (Math.min(c.b[2], cx + W / 2 / k) - Math.max(c.b[0], cx - W / 2 / k)) * (Math.min(c.b[3], cy + Hh / 2 / k) - Math.max(c.b[1], cy - Hh / 2 / k))]).sort((x, y) => x[0] - y[0]); for (const t of T) n += t[1]; for (const t of T) { a += t[1]; if (a >= n / 2) return t[0]; } return T[T.length - 1][0]; };\n  const opens = (l, c, z) =>")
r("(c.typical || l.typical || 1) * c.P.s * z >= l.px && W / z * KM <= l.span)","(c.P.i === -1 && l.mid || size1(l, c)) * z >= l.px && W / z * KM <= l.span)")
r("for (const l of L) { const ok = l.plain || allowed(l.i);","for (const l of L) { const ok = l.plain || allowed(l.i); l.mid = m && m.even && !l.plain && !l.partial ? together(l) : 0;")
r("m = { light:","m = { even: o.even ?? 1, light:")
open(dst,'w').write(s)
