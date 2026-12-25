# a change of level (states to counties, counties to tracts, and back) melts from the old picture into the new one, also while the map moves,
# and a half-drawn change is never on show: the old picture stays on top until the new one is whole. python3 pxf.py web/us/map-zoom.js (after px15)
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("  flat: [H + 'void main()","""  melt: [H + 'uniform vec4 bx,tw;out vec2 v;void main(){int m=gl_VertexID;vec2 q=vec2(m==1||m==3||m==4?1:0,m==2||m==4||m==5?1:0);v=q;vec2 p=mix(bx.xy,bx.zw,q);gl_Position=vec4(dot(tw.xy,p),dot(tw.zw,p),0,1);}', H + 'in vec2 v;uniform sampler2D T;uniform float al;uniform vec4 full;out vec4 o;void main(){vec2 e=smoothstep(full.xy,full.xy+.1,v)*(1.-smoothstep(full.zw-.1,full.zw,v));o=vec4(texture(T,v).rgb,1)*al*e.x*e.y;}'],
  flat: [H + 'void main()""")
# the old picture, kept as one texture the size of the screen
r("  // the best sheet for this moment: it covers","""  const old = [null, null]; let melting = null; const keepOld = (p, hold) => { if (o.melt === false || bare || !p || !p.b || !act_()) return; const i = melting ? 1 - melting.i : 0, W0 = cv.width, H0 = cv.height; let q = old[i]; if (!q || q.w !== W0 || q.h !== H0) { if (q) { gl.deleteTexture(q.t); gl.deleteFramebuffer(q.f); } q = old[i] = { w: W0, h: H0, t: gl.createTexture(), f: gl.createFramebuffer() }; gl.bindTexture(gl.TEXTURE_2D, q.t); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, W0, H0); for (const [a, b] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, a, b); gl.bindFramebuffer(gl.FRAMEBUFFER, q.f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, q.t, 0); }
    gl.bindFramebuffer(gl.FRAMEBUFFER, q.f); gl.viewport(0, 0, W0, H0); const v = view(); aim(v); begin(); const s = rectOf(v, p.k, p.a), w = s[2] - s[0], h = s[3] - s[1]; if (wide && wide !== p && !holds(p.b, s, 2)) showSheet(wide, 1); showSheet(p, 1); if (melting) showOld(melting);
    melting = { i, v, a: 1, hold: hold && speed[2] > -2e-4 ? 700 : 0, full: [p.b[0] - s[0] > 2 ? (p.b[0] - s[0]) / w : -.2, s[3] - p.b[3] > 2 ? (s[3] - p.b[3]) / h : -.2, s[2] - p.b[2] > 2 ? 1 - (s[2] - p.b[2]) / w : 1.2, p.b[1] - s[1] > 2 ? 1 - (p.b[1] - s[1]) / h : 1.2] }; gl.bindFramebuffer(gl.FRAMEBUFFER, null); m.melts = (m.melts || 0) + 1; };
  const showOld = g => { const v = view(), t = v.a - g.v.a, c = Math.cos(t), n = Math.sin(t), x = v.x * c + v.y * n, y = v.y * c - v.x * n, z = v.k / g.v.k, X = (g.v.x - x) * v.k / (W / 2), Y = -(g.v.y - y) * v.k / (Hh / 2), u = use('melt'); gl.uniform4f(u.bx, X - z, Y - z, X + z, Y + z); gl.uniform4f(u.tw, c, n * cv.height / cv.width, -n * cv.width / cv.height, c); const out = .2 * clamp((1 - z) * 10, 0, 1); gl.uniform4f(u.full, Math.max(g.full[0], out - .2), Math.max(g.full[1], out - .2), Math.min(g.full[2], 1.2 - out), Math.min(g.full[3], 1.2 - out)); gl.uniform1f(u.al, ease(g.a) * clamp((z - .72) * 5, 0, 1)); gl.bindTexture(gl.TEXTURE_2D, old[g.i].t); gl.bindVertexArray(none); gl.drawArrays(gl.TRIANGLES, 0, 6); };
  const melt = dt => { const g = melting; if (!g) return false; if (bare) { melting = null; return false; } if (g.hold > 0 && shownSheet && isLate(shownSheet)) g.hold -= dt; else { g.hold = 0; g.a -= Math.min(dt, 34) / (speed[2] < -2e-4 ? 110 : 260); } if (g.a <= 0 || k / g.v.k < .73) { melting = null; return false; } showOld(g); return true; };
  // the finest level on show in a sheet
  const finest = p => { let f = -1; const v = view(); for (const [c, x] of p.drawn) if (x && !L[c.level].plain && c.level > f && (!c.b || inView(c.b, v))) f = c.level; return f; };
  // the best sheet for this moment: it covers""")
r("if (b && b !== shownSheet) { fading =","if (b && b !== shownSheet) { if (shownSheet && shownSheet.b && !(melting && melting.hold > 0) && shownSheet.era === b.era && finest(shownSheet) !== finest(b)) { keepOld(shownSheet, true); gl.bindFramebuffer(gl.FRAMEBUFFER, onto_); gl.viewport(0, 0, cv.width, cv.height); aim(view()); begin(); } fading =")
r("if (!l.open && got === w.length) { l.open = true;","if (!l.open && got === w.length) { if (act && ready && !opening && shownSheet) keepOld(shownSheet, true); l.open = true;")
r("gl.bindFramebuffer(gl.FRAMEBUFFER, onto ? onto.f : null); // shapes","onto_ = onto ? onto.f : null; gl.bindFramebuffer(gl.FRAMEBUFFER, onto_); // shapes")
r("    const t3 = performance.now(); work_.map","    if (melt(dt)) more = true; const t3 = performance.now(); work_.map")
r("  let roof = 8e4, slow = 0,","  let onto_ = null; const act_ = () => moving || to || fly || glide;\n  let roof = 8e4, slow = 0,")
r("if (t === 'screen') { warmBusy = k;","if (t === 'screen') { if (k === 'pic') prog('melt'); warmBusy = k;")
open(dst,'w').write(s); print('pxf')
