# python3 pxv.py MAP-ZOOM.js (after pxn.py): Styles drawn only with the simple steps that Places and Gravity already use.
# The colors are always drawn by 'fill'. Stripes are a second pass ('pat'): no float pictures, no values carried from corner to corner, the place on the ground comes from the dot on screen.
# Borders ('band') are a ready list of only the sides that have a border, one list per group, two reads a corner (was about six) and everything else the same for a whole call.
import sys
f=sys.argv[1];s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# programs
cut("  fillg: [V + ","  // a border on each side of a line","""  pat: [V + 'layout(location=0)in vec2 a;layout(location=1)in float i;uniform sampler2D C;uniform float gn;void main(){int k=int(i+.5);float g=texelFetch(C,ivec2(k&255,k>>8),0).a*255.;gl_Position=abs(g-gn)<.5?vec4(at(a),0,1):vec4(2,2,2,1);}',
    H + 'uniform vec4 I,J,B;uniform vec2 r0;out vec4 o;void main(){vec2 f=gl_FragCoord.xy,r=vec2(dot(J.xy,f),dot(J.zw,f))+r0,e=abs(fract(r)-.5)*B.y;float x=B.x<1.5?e.y:B.x<2.5?min(e.x,e.y):length(e),a=clamp(B.z*.5+.5-x,0.,1.)*I.a;o=vec4(I.rgb*a,a);}'],
""")
cut("  band: [V + ","  words: [H + ","""  band: [V + 'uniform vec2 S;uniform sampler2D C;uniform float w,z;uniform int b0;out vec2 v;void main(){int n=(gl_VertexID>>2)+b0,m=gl_VertexID&3;ivec2 t=ivec2((n&1023)*2,n>>10);vec4 s=texelFetch(C,t,0),e=texelFetch(C,t+ivec2(1,0),0);vec2 a=at(s.xy)*S*.5,d=at(s.zw)*S*.5-a;float l=max(length(d),1e-4);d/=l;float X=float(m&1),y=m>1?e.w*(w+1.):0.,h=clamp(mix(e.y,e.z,X)*-2.*y,-l*.5-8.,l*.5+8.),x=X*l+h;v=vec2(x+e.x*z,y);gl_Position=vec4((a+d*x+vec2(-d.y,d.x)*y)/S*2.,0,1);}',
    H + 'in vec2 v;uniform vec4 c;uniform float w,dash,every;out vec4 o;void main(){float t=abs(v.y),a=clamp(w+.5-t,0.,1.);if(dash>.5){float x=abs(fract(v.x/every)-.5)*every;a=dash<1.5?a*clamp(every*.3+.5-x,0.,1.):clamp(w*.5+.5-length(vec2(x,t-w*.5)),0.,1.);}a*=c.a;o=vec4(c.rgb*a,a);}'],
""")
r("k !== 'band' && k !== 'fillg') prog(k)","k !== 'band' && k !== 'pat') prog(k)")
r("['fill', 'line', 'thin', 'fillg', 'band', 'pic'","['fill', 'line', 'thin', 'pat', 'band', 'pic'")
r("k !== 'fillg' && k !== 'band') warmList","k !== 'pat' && k !== 'band') warmList")
r("k === 'fill' || k === 'fillg') { const c","k === 'fill' || k === 'pat') { const c")
r("if (k === 'band') { put('D', warmT.i, 1); put('K', warmT.c, 2); } if (u.Y) put('Y', warmT.g, 3); ","")
r(", i: texture(() => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32UI, 1, 1, 0, gl.RGBA_INTEGER, gl.UNSIGNED_INT, new Uint32Array(4))) };"," };")
# helpers: looks_ and themed go
cut("  let looksT = null, looksOf = -1;","  const themed = ","")
cut("  const themed = u =>","  const sideGrid = ","""  // stripes, crosses and dots are tied to the ground, so they move with the map; their spacing doubles or halves as it zooms
  const dressed = () => GR && GR.themes.some(t => t.wash || KIND[t.pattern]);
  const patOn = (c, a, d0, d1, on) => { const d = c.d, l = L[c.level]; return !GR || l.plain || !c.gr ? [] : GR.themes.flatMap((t, i) => !KIND[t.pattern] ? [] : [[i, patRuns(c, i, d0, d1)]]).filter(q => q[1].length); };
  const patRuns = (c, g, from, to) => { let q = c.patR; if (!q || q.of !== c.gr || !Object.prototype.hasOwnProperty.call(c, 'patR')) { q = c.patR = { of: c.gr, d: [] }; } let r = q.d[g]; if (!r) { r = q.d[g] = []; const st = c.d.start, b = 1 << g; for (let i = 0; i < c.d.N; i++) if (c.gr[i] & b && st[i + 1] > st[i]) { if (r.length && st[i] - r[r.length - 1] < 1500) r[r.length - 1] = st[i + 1]; else r.push(st[i], st[i + 1]); } } const o = []; for (let j = 0; j < r.length; j += 2) { const a = Math.max(from, r[j]), z = Math.min(to, r[j + 1]); if (a < z) o.push(a, z); if (r[j] >= to) break; } return o; };
  const pats = (o, c, a, from, to, on) => { for (const [g, r] of patOn(c, a, from, to, on)) for (let j = 0; j < r.length; j += 2) work(o, r[j + 1] - r[j], 6e4, (i, n) => { const t = GR.themes[g], u = use('pat'), z = sized(), g1 = pace(1, z), gap = (t.gap || 8) * g1, w = (t.angle || 0) * Math.PI / 180, p = Math.cos(w), q = Math.sin(w), ax = -M[2] / M[0], ay = -M[3] / M[1], x = Math.fround(ax * turned[0] + ay * turned[1]), y = Math.fround(ay * turned[0] - ax * turned[1]), U = (x * p + y * q) / gap, W_ = (y * p - x * q) / gap, vw = SZ ? SZ[0] : cv.width, vh = SZ ? SZ[1] : cv.height, sx = 2 / vw / M[0], sy = 2 / vh / M[1], X0 = SZ && SZ[2] || 0, Y0 = SZ && SZ[3] || 0;
      const P = (ex, ey) => { const px = ex * turned[0] + ey * turned[1], py = ey * turned[0] - ex * turned[1]; return [(px * p + py * q) / gap, (py * p - px * q) / gap]; }, A = P(sx, 0), B = P(0, sy), Z = P(-(1 + X0 * 2 / vw) / M[0], -(1 + Y0 * 2 / vh) / M[1]), I = hex(t.ink || '#000000', (t.inked ?? 1) * a), h = hex(...st.hover); if (on >= 0) for (let e = 0; e < 3; e++) I[e] += (h[e] - I[e]) * h[3];
      gl.uniform4f(u.J, A[0], B[0], A[1], B[1]); gl.uniform2f(u.r0, Z[0] + U - Math.floor(U), Z[1] + W_ - Math.floor(W_)); gl.uniform4fv(u.I, I); gl.uniform4f(u.B, KIND[t.pattern], gap * z, (t.thick || 1) * R * res, 0); gl.uniform1f(u.gn, 254 - g); gl.bindTexture(gl.TEXTURE_2D, c.color); gl.bindVertexArray(c.vao); gl.drawElements(gl.TRIANGLES, n, gl.UNSIGNED_INT, (r[j] + i) * 4); }); };
""")
cut("  const sideGrid = a =>","  const fillView = ","""  // the borders of one cut, ready to draw: for each group with a border, only the sides that carry it, in runs with their own boxes
  const edgesOf = c => { const d = c.d, on = GR.themes.reduce((n, t, i) => n | (t.border && t.border !== 'none' ? 1 << i : 0), 0), q = c.bandS; if (q && Object.prototype.hasOwnProperty.call(c, 'bandS') && q.of === c.gr && q.on === on) return q; if (q && q.t && Object.prototype.hasOwnProperty.call(c, 'bandS')) gl.deleteTexture(q.t); const E = c.bandS = { of: c.gr, on, t: null, g: [] }, G = c.gr, sides = d.bandSide, B = d.band, P = d.bandParts, tilt = new Int16Array(sides.buffer, sides.byteOffset, sides.length * 2), along = new Float32Array(sides.buffer, sides.byteOffset, sides.length); if (!G || !on) return E;
    let n = 0; for (let i = 0; i < sides.length; i += 4) { const a = sides[i] & 65535, b = sides[i] >>> 16; if (a !== 65535 && G[a] & on) n++; if (b !== 65535 && G[b] & on) n++; } if (!n) return E; const rows = Math.ceil(n / 1024), D = new Float32Array(rows * 8192); let at = 0;
    for (let g = 0; g < 8; g++) if (on >> g & 1) { const bit = 1 << g, runs = []; for (let j = 0; j < P.length; j += 6) { const p0 = at; for (let i = P[j] / 6 | 0, e = P[j + 1] / 6; i < e; i++) { const k = i * 4, w = sides[k]; if (!w && B[k] === B[k + 2] && B[k + 1] === B[k + 3]) continue; for (let s = 0; s < 2; s++) { const id = s ? w >>> 16 : w & 65535; if (id === 65535 || !(G[id] & bit)) continue; const o = at++ * 8; D[o] = B[k]; D[o + 1] = B[k + 1]; D[o + 2] = B[k + 2]; D[o + 3] = B[k + 3]; D[o + 4] = along[k + 1]; D[o + 5] = Math.max(-1, tilt[k * 2 + 4] / 32767); D[o + 6] = Math.max(-1, tilt[k * 2 + 5] / 32767); D[o + 7] = s ? 1 : -1; } } if (at > p0) runs.push(p0 * 6, at * 6, P[j + 2], P[j + 3], P[j + 4], P[j + 5]); } E.g[g] = runs; }
    E.t = texture(() => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, 2048, rows, 0, gl.RGBA, gl.FLOAT, D)); return E; };
  const bands = (o, c, v, a, px) => { const d = c.d; if (!d.bandSide || !d.bandSide.length || !GR.themes.some(t => t.border && t.border !== 'none')) return; const f = clamp((px - 9) / 38, 0, 1); if (f < .1) return; const E = edgesOf(c);
    if (E.t) E.g.forEach((runs, g) => { const r = near(runs, v, 5 / v.k), t = GR.themes[g], wd = t.wide || 2, every = t.border === 'dotted' ? wd * 2.2 : 5 + wd * 2.4; for (let j = 0; j < r.length; j += 2) for (let i = r[j]; i < r[j + 1]; i += QN * 6) { const q = Math.min(QN * 6, r[j + 1] - i); o.push([q, () => { const u = use('band'), z = sized(); gl.uniform4fv(u.c, hex(t.line || '#000000', (t.lined ?? 1) * a)); gl.uniform1f(u.w, wd * f * R * res); gl.uniform1f(u.dash, EDGE[t.border] || 0); gl.uniform1f(u.every, every * pace(1, z) * z); gl.uniform1f(u.z, z); gl.uniform1i(u.b0, i / 6);
      gl.bindTexture(gl.TEXTURE_2D, E.t); gl.bindVertexArray(corners()); gl.drawElements(gl.TRIANGLES, q, gl.UNSIGNED_SHORT, 0); gl.bindVertexArray(none); }]); } }); };
""")
r("on = -9) => work(o, to - from, 6e4, (i, q) => { const u = use(dressed() && !L[c.level].plain ? 'fillg' : 'fill'); if (u.GP || u['GP[0]']) themed(u); ","on = -9) => { work(o, to - from, 6e4, (i, q) => { const u = use('fill'); ")
i=s.index("on = -9) => { work(o, to - from, 6e4");j=s.index("(from + i) * 4); });",i);s=s[:j]+"(from + i) * 4); }); if (GR && c.gr) pats(o, c, a, from, to, on); };"+s[j+len("(from + i) * 4); });"):]
# washes are part of the colors; the color picture keeps one size with or without groups
r("all = n + (GR && d.out ? d.out.N : 0)","all = n + (d.out ? d.out.N : 0)")
r("for (let i = n; i < all; i++) px[i * 4 + 3] = l.plain ? 255 : sort(d.out.cols, i - n);","for (let i = n; i < all; i++) px[i * 4 + 3] = l.plain || !GR ? 255 : sort(d.out.cols, i - n); if (GR && !l.plain) { const W = GR.themes.map(t => t.wash && hex(t.wash === 'clear' ? S.land : t.wash, t.washed ?? 1)); if (W.some(w => w)) for (let i = 0; i < n; i++) { const w = W[254 - px[i * 4 + 3]]; if (w) for (let e = 0; e < 3; e++) px[i * 4 + e] = px[i * 4 + e] * (1 - w[3]) + w[e] * 255 * w[3] + .5; } }")
r("if (!same) look++; era++; ask(); return m; }, theme(i, t) { Object.assign(GR.themes[i], t); era++;","if (!same || washed !== washes()) look++; era++; ask(); return m; }, theme(i, t) { const washed = washes(); Object.assign(GR.themes[i], t); if (washed !== washes()) look++; era++;")
r("const same = g && GR && g.of === GR.of; GR =","const same = g && GR && g.of === GR.of, washed = washes(); GR =")
r("let GR = null; const KIND","let GR = null; const washes = () => GR ? GR.themes.map(t => t.wash ? t.wash + (t.washed ?? 1) : '').join() : ''; const KIND")
r("g.edge, g.bandT, g.bandS]) t && gl.deleteTexture(t)","g.edge, g.bandS && g.bandS.t]) t && gl.deleteTexture(t)")
r("SZ = [a[2], a[3]]; const b = t === p ? a : [0, 0, a[2], a[3]];","const b = t === p ? a : [0, 0, a[2], a[3]]; SZ = [a[2], a[3], b[0], b[1]];")
open(f,'w').write(s);print('ok',f)
