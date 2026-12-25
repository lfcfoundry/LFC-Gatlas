# Styles, drawn the light way: python3 px7.py web/us/map-zoom.js  (runs last)
import sys,re
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# 1. how a border turns at each joint is worked out once, in the helper, instead of five reads for every corner in every picture. Four numbers per piece: the two places, the way along, the two turns, nothing
r("const inner = LN.subarray(0, nL), edge = LE.subarray(0, nE);","""const inner = LN.subarray(0, nL), edge = LE.subarray(0, nE), nB = SL.length / 2, SM = new Uint32Array(nB * 4); if (geo) { const tan = new Float64Array(nB * 2); for (let i = 1; i < nB; i++) { if (SL[i * 2] !== SL[i * 2 - 2]) continue; const a = i * 4 - 4, b = i * 4; if (BL[a + 2] !== BL[b] || BL[a + 3] !== BL[b + 1]) continue; let x = BL[b] - BL[a], y = BL[b + 1] - BL[a + 1], X = BL[b + 2] - BL[b], Y = BL[b + 3] - BL[b + 1], l = Math.hypot(x, y), m = Math.hypot(X, Y); if (!(l > 0 && m > 0)) continue; x /= l; y /= l; X /= m; Y /= m; const p = x + X, q = y + Y; if (p * p + q * q <= .1) continue; const t = (e, g) => Math.max(-2, Math.min(2, (p * g - q * e) / (p * e + q * g))); tan[i * 2 - 1] = t(x, y); tan[i * 2] = t(X, Y); }
      for (let i = 0; i < nB; i++) { SM[i * 4] = SL[i * 2]; SM[i * 4 + 1] = SL[i * 2 + 1]; SM[i * 4 + 2] = (Math.round(tan[i * 2] * 16383) & 65535 | (Math.round(tan[i * 2 + 1] * 16383) & 65535) << 16) >>> 0; } }""")
r("bandSide: Uint32Array.from(SL)","bandSide: SM")
r("for (let i = 0; i < sides.length; i += 2) { const a = sides[i] & 65535, b = sides[i] >>> 16; M[i >> 10] |=","for (let i = 0; i < sides.length; i += 4) { const a = sides[i] & 65535, b = sides[i] >>> 16; M[i >> 11] |=")
r("new Uint8Array(Math.ceil(sides.length / 1024))","new Uint8Array(Math.ceil(sides.length / 2048))")
r("const h = Math.max(1, Math.ceil(a.length / 4096)), p = new Uint32Array(4096 * h);","const h = Math.max(1, Math.ceil(a.length / 8192)), p = new Uint32Array(8192 * h);")
r("gl.RG32UI, 2048, h, 0, gl.RG_INTEGER,","gl.RGBA32UI, 2048, h, 0, gl.RGBA_INTEGER,")
# 2. two small programs in place of the two big ones. The looks of the groups sit in a tiny picture (Y): rows ink, pattern, wash, line, border
i=s.index("  fillg: [V + "); j=s.index("\n",i)
FG=s[i:j]
def f(a,b):
    global FG
    assert FG.count(a)==1,(FG.count(a),a); FG=FG.replace(a,b)
f("uniform vec4 GA[8],GB[8],GC[8],GP[8];","uniform sampler2D Y;uniform float g1;uniform vec4 GP[8];")
f("c=mix(c,GC[g].rgb,GC[g].a);B=GB[g];if(B.x>.5){I=GA[g];","vec4 W=texelFetch(Y,ivec2(g,2),0);c=mix(c,W.rgb,W.a);B=texelFetch(Y,ivec2(g,1),0);if(B.x>.5){B.y*=g1;I=texelFetch(Y,ivec2(g,0),0);")
s=s[:i]+FG+s[j:]
i=s.index("  // a border on each side of a line, in the style"); j=s.index("  words: [H +",i)
s=s[:i]+"""  // a border on each side of a line, in the style of the place on that side. Pieces that follow each other share a slanted end, so nothing is drawn twice and nothing has to be cut away
  band: [V + 'uniform vec2 S;uniform sampler2D C,K,Y;uniform highp usampler2D D;uniform float f,z,g1;uniform int b0;out vec2 v;flat out vec4 c0,c1;flat out vec3 s0,s1;ivec2 t(int n){return ivec2(n&2047,n>>11);}int gr(uint q){int k=int(q);if(k==65535)return 8;int g=254-int(texelFetch(K,ivec2(k&255,k>>8),0).a*255.+.5);return g<8?g:8;}'
    + 'void main(){int n=(gl_VertexID>>2)+b0,m=gl_VertexID&3;uvec4 w=texelFetch(D,t(n),0);int i=gr(w.r&65535u),k=gr(w.r>>16);vec4 A=texelFetch(Y,ivec2(i,4),0),B=texelFetch(Y,ivec2(k,4),0),s=texelFetch(C,t(n),0);c0=texelFetch(Y,ivec2(i,3),0);c1=texelFetch(Y,ivec2(k,3),0);s0=vec3(A.x*f,A.y,A.z*g1);s1=vec3(B.x*f,B.y,B.z*g1);vec2 a=at(s.xy)*S*.5,d=at(s.zw)*S*.5-a;float l=max(length(d),1e-4);d/=l;bool X=(m&1)==1;float y=m>1?(s1.x>0.?s1.x+1.:0.):(s0.x>0.?-s0.x-1.:0.),h=unpackSnorm2x16(w.b)[m&1]*-2.*y;h=clamp(h,-l*.5-8.,l*.5+8.);float x=(X?l:0.)+h;v=vec2(x+uintBitsToFloat(w.g)*z,y);gl_Position=vec4((a+d*x+vec2(-d.y,d.x)*y)/S*2.,0,1);if(s0.x+s1.x<=.05)gl_Position=vec4(2,2,2,1);}',
    H + 'in vec2 v;flat in vec4 c0,c1;flat in vec3 s0,s1;uniform float al;out vec4 o;void main(){vec3 b=v.y>0.?s1:s0;vec4 c=v.y>0.?c1:c0;float t=abs(v.y),a=clamp(b.x+.5-t,0.,1.);if(b.y>.5){float p=b.z,x=abs(fract(v.x/p)-.5)*p;a=b.y<1.5?a*clamp(p*.3+.5-x,0.,1.):clamp(b.x*.5+.5-length(vec2(x,t-b.x*.5)),0.,1.);}a*=c.a*al*step(.01,b.x);o=vec4(c.rgb*a,a);}'],
"""+s[j:]
# the picture of looks: written only when a look changes
i=s.index("  const themed = u => {"); j=s.index("  const sideGrid = a =>",i)
s=s[:i]+"""  let looksT = null, looksOf = -1; const looks_ = () => { gl.activeTexture(gl.TEXTURE3); if (looksOf !== era || !looksT) { looksOf = era; const p = new Float32Array(16 * 5 * 4), put = (row, i, v) => p.set(v, (row * 16 + i) * 4); GR.themes.forEach((t, i) => { put(0, i, hex(t.ink || '#000000', t.inked ?? 1)); put(1, i, [KIND[t.pattern] || 0, t.gap || 8, (t.thick || 1) * R * res, 0]); if (t.wash) put(2, i, hex(t.wash === 'clear' ? S.land : t.wash, t.washed ?? 1)); put(3, i, hex(t.line || '#000000', t.lined ?? 1)); const w = t.wide || 2; put(4, i, [t.border && t.border !== 'none' ? w : 0, EDGE[t.border] || 0, t.border === 'dotted' ? w * 2.2 : 5 + w * 2.4, 0]); }); looksT ? gl.bindTexture(gl.TEXTURE_2D, looksT) : looksT = texture(() => {}); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, 16, 5, 0, gl.RGBA, gl.FLOAT, p); } else gl.bindTexture(gl.TEXTURE_2D, looksT); gl.activeTexture(gl.TEXTURE0); };
  const themed = u => { const z = sized(), g1 = pace(1, z), ax = -M[2] / M[0], ay = -M[3] / M[1], x = Math.fround(ax * turned[0] + ay * turned[1]), y = Math.fround(ay * turned[0] - ax * turned[1]); looks_(); gl.uniform1i(u.Y, 3); gl.uniform1f(u.z, z); gl.uniform1f(u.g1, g1); gl.uniform2f(u.go, x, y);
    GR.themes.forEach((t, i) => { if (!KIND[t.pattern]) return; const gap = (t.gap || 8) * g1, g = (t.angle || 0) * Math.PI / 180, c = Math.cos(g), n = Math.sin(g), U = (x * c + y * n) / gap, V_ = (y * c - x * n) / gap; gP.set([U - Math.floor(U), V_ - Math.floor(V_), c, n], i * 4); }); gl.uniform4fv(at_(u, 'GP'), gP); };
"""+s[j:]
i=s.index("GR.themes.forEach((t, i) => { bA.set("); j=s.index("gl.uniform1f(u.al, a); gl.uniform1f(u.f, f);",i)
s=s[:i]+"looks_(); gl.uniform1i(u.Y, 3); gl.uniform1f(u.g1, pace(1, z) * z); gl.uniform1f(u.al, a); gl.uniform1f(u.f, f * R * res);"+s[j+len("gl.uniform1f(u.al, a); gl.uniform1f(u.f, f);"):]
r(" gl.uniform4fv(at_(u, 'BA'), bA); gl.uniform4fv(at_(u, 'BB'), bB);","")
r(", gA = new Float32Array(32), gB = new Float32Array(32), gC = new Float32Array(32), gP = new Float32Array(32), bA = new Float32Array(32), bB = new Float32Array(32)",", gP = new Float32Array(32)")
open(dst,'w').write(s); print('px7')
s=open(dst).read()
# 3. the first use of a drawing program on each kind of picture can take a phone a third of a second. It is done ahead, one at a time, while the map rests
r("  let topFull = -1, SZ = null;","""  // everything the map may ever draw with, each used once out of sight before it is needed. A finger on the map stops it, rest starts it again
  let warmList = null, warmBusy = false, warmDue = 0; const steps = [];
  const warmUp = () => { if (warmBusy || warmDue || o.warm === false || warmList && !warmList.length) return; warmDue = setTimeout(() => { warmDue = 0; const act = moving || to || fly || glide || opening || bare || !L[first].cells.some(c => c.state === 3); if (act) { if (opening) setTimeout(warmUp, 150); return; } if (!warmList) { warmList = []; const kinds = ready ? ['sheet', 'smooth', 'smooth strip', 'quick', 'screen'] : ['screen']; for (const k of ['fill', 'line', 'thin', 'fillg', 'band', 'pic', 'crisp', 'words']) for (const t of k === 'pic' || k === 'crisp' || k === 'words' ? ['screen'] : kinds) if (t !== 'screen' || !ready || k !== 'fillg' && k !== 'band') warmList.push([k, t]); }
      const next = warmList.shift(); if (!next) return; const [k, t] = next; if (t === 'screen') { warmBusy = k; ask(); return; } const spot = t === 'sheet' ? sheets[0] : t === 'smooth' ? pot(0) : t === 'smooth strip' ? pot(1) : t === 'quick' ? pot(3, null, true) : null, t0 = performance.now(); if (t === 'sheet' && !spot) { warmList.push(next); if (warmList.length > 1) warmUp(); return; }
      gl.bindFramebuffer(gl.FRAMEBUFFER, spot ? spot.f : null); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.enable(gl.SCISSOR_TEST); gl.scissor(0, 0, 1, 1); gl.viewport(0, 0, 8, 8); SZ = [8, 8]; aim({ x: 0, y: 0, w: 4, h: 4, a: 0 }); warmDraw(k); SZ = null; gl.disable(gl.SCISSOR_TEST); gl.bindVertexArray(none); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      warmBusy = true; const f = gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0); gl.flush(); const look_ = () => { const q = gl.clientWaitSync(f, 0, 0); if (q === gl.TIMEOUT_EXPIRED && performance.now() - t0 < 3000) return setTimeout(look_, 8); gl.deleteSync(f); warmBusy = false; steps.push([k, t, Math.round(performance.now() - t0)]); warmUp(); }; setTimeout(look_, 4); }, 30); };
  let warmT = null; const warmDraw = k => { const u = use(k); warmT ||= { c: texture(() => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4))), g: texture(() => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, 1, 1, 0, gl.RGBA, gl.FLOAT, new Float32Array(4))), i: texture(() => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32UI, 1, 1, 0, gl.RGBA_INTEGER, gl.UNSIGNED_INT, new Uint32Array(4))) };
    const put = (n, t, at) => { if (!u[n]) return; gl.uniform1i(u[n], at); gl.activeTexture(gl.TEXTURE0 + at); gl.bindTexture(gl.TEXTURE_2D, t); }; if (k === 'band') { put('D', warmT.i, 1); put('K', warmT.c, 2); } if (u.Y) put('Y', warmT.g, 3); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, k === 'band' || k === 'line' || k === 'thin' ? warmT.g : warmT.c); if (u.al) gl.uniform1f(u.al, 0); if (u.w) gl.uniform1f(u.w, 1); if (u.c) gl.uniform4f(u.c, 0, 0, 0, 0);
    if (k === 'band' || k === 'line') { gl.bindVertexArray(corners()); gl.drawElements(gl.TRIANGLES, 6, gl.UNSIGNED_SHORT, 0); } else if (k === 'thin') { gl.bindVertexArray(none); gl.drawArrays(gl.LINES, 0, 2); } else if (k === 'fill' || k === 'fillg') { const c = L[first].cells.find(c => c.state === 3 && c.vao || c.cuts && c.cuts[0]), g = c.cuts ? c.cuts[0] : c; gl.bindVertexArray(g.vao); gl.drawElements(gl.TRIANGLES, 3, gl.UNSIGNED_INT, 0); } else if (k !== 'words') { gl.bindVertexArray(none); gl.drawArrays(gl.TRIANGLES, 0, 6); } else if (wordsVao) { gl.bindVertexArray(wordsVao); gl.drawArrays(gl.TRIANGLES, 0, 0); } };

  let topFull = -1, SZ = null;""")
r("    if (more || moving) ask(); else last = 0;\n  };","    if (more || moving) ask(); else last = 0; if (!act()) warmUp();\n  };")
# on the screen itself it must happen inside a frame, before the map is drawn over it
r("gl.viewport(0, 0, cv.width, cv.height); aim(view()); begin();\n","gl.viewport(0, 0, cv.width, cv.height); aim(view()); begin(); if (typeof warmBusy === 'string') { const k = warmBusy; warmBusy = false; gl.enable(gl.SCISSOR_TEST); gl.scissor(0, 0, 1, 1); warmDraw(k); gl.disable(gl.SCISSOR_TEST); steps.push([k, 'screen', 0]); }\n")
assert s.count("\n  m = { ")==1; s=s.replace("\n  m = { ","\n  m = { get prepared() { return { left: o.warm === false ? 0 : warmList ? warmList.length + (warmBusy ? 1 : 0) : -1, steps }; }, ")
open(dst,'w').write(s); print('px7 warm')
