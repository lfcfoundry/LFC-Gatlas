# highways over hexagons: while the map moves the lines come from one picture kept a little larger than the screen, renewed every 15% of zoom or when the screen leaves it; at rest they are drawn directly, sharp. python3 px47.py MAP-ZOOM.js MAP-ROADS.js
import sys
def patch(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
patch(sys.argv[1],[("repaint() { (look++, era++); ask(); } },","""repaint() { (look++, era++); ask(); },
      // draw into a picture of its own with clear ground, w by h dots, then go on where the screen was
      aside(q, w, h, v, fn) { if (!q.f) q.f = gl.createFramebuffer(); if (!q.t || q.w !== w || q.h !== h) { if (q.t) gl.deleteTexture(q.t); q.t = texture(() => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null), gl.LINEAR); q.w = w; q.h = h; gl.bindFramebuffer(gl.FRAMEBUFFER, q.f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, q.t, 0); } gl.bindFramebuffer(gl.FRAMEBUFFER, q.f); gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); SZ = [w, h]; aim(v); try { fn(); } finally { SZ = null; gl.bindFramebuffer(gl.FRAMEBUFFER, onto_); gl.viewport(0, 0, cv.width, cv.height); aim(view()); } } },""")])
patch(sys.argv[2],[
("const clamp = (x, a, b) =>","""// the kept picture: its four corners on the map
const KEPT = [H + 'uniform vec4 M;uniform vec2 A;uniform vec2 S;uniform vec4 p,q;out vec2 v;vec2 at(vec2 p){return vec2(p.x*A.x-p.y*A.y,p.x*A.y+p.y*A.x)*M.xy+M.zw;}void main(){int i=gl_VertexID;v=vec2(i&1,i>>1);gl_Position=vec4(at(i==0?p.xy:i==1?p.zw:i==2?q.xy:q.zw),0,1);}',
  H + 'in vec2 v;uniform sampler2D C;out vec4 o;void main(){o=texture(C,v);if(o.a<=0.)discard;}'];
const clamp = (x, a, b) =>"""),
("T.prog('road', ROAD);","T.prog('road', ROAD); T.prog('roadkept', KEPT); const kept = { k: 0 }; let came = 0, bakedAt = 0;"),
("m.roadBytes = (m.roadBytes || 0)","came++; m.roadBytes = (m.roadBytes || 0)"),
("if (o.over && o.over()) { const q = []; paint(q, v, (l, P, w, f)","""if (o.over && o.over()) { const live = v => { const q = []; paint(q, v, (l, P, w, f)"""),
("for (const w of q) w[1](); short = false; return waiting(); }","""for (const w of q) w[1](); };
        if (now - calm > 140) { live(v); short = false; return waiting(); }
        const [W, h, dpr] = T.size, G_ = Math.min(1.25, 4096 / Math.max(W, h)), c = Math.cos(v.a || 0), s = Math.sin(v.a || 0), sig = on.join() + look + dark() + W + ' ' + h, turn = kept.k ? Math.abs((v.a || 0) - kept.a) : 0;
        // does the kept picture still hold the whole screen, at nearly this size?
        const holds = () => { if (kept.sig !== sig || kept.k / v.k > 1.16 || v.k / kept.k > 1.16 || turn > .5) return false; const C = Math.cos(kept.a), D = Math.sin(kept.a); for (const [i, j] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const X = i * v.w, Y = j * v.h, x = X * c + Y * s, y = Y * c - X * s, wx = x + v.x0_, wy = y + v.y0_, dx = wx - kept.x, dy = wy - kept.y; if (Math.abs(dx * C - dy * D) > kept.hw || Math.abs(dx * D + dy * C) > kept.hh) return false; } return true; };
        // the middle of the screen on the map, before the turn
        v.x0_ = v.x * c + v.y * s; v.y0_ = v.y * c - v.x * s;
        if (!holds() || kept.came !== came && now - bakedAt > 120) { const dir = kept.k && kept.sig === sig ? Math.sign(v.k - kept.last) : 0, g = G_, z = v.k * (dir > 0 ? 1.08 : dir < 0 ? .93 : 1), u = { ...v, k: z, w: v.w * v.k / z * g, h: v.h * v.k / z * g }; T.aside(kept, Math.round(W * g), Math.round(h * g), u, () => live(u)); Object.assign(kept, { sig, came, k: z, a: v.a || 0, x: v.x0_, y: v.y0_, hw: u.w, hh: u.h }); bakedAt = now; m.roadKept = (m.roadKept || 0) + 1; }
        kept.last = v.k; { const C = Math.cos(kept.a), D = Math.sin(kept.a), P = (i, j) => { const X = i * kept.hw, Y = j * kept.hh; return [kept.x + X * C + Y * D, kept.y + Y * C - X * D]; }, u = T.use('roadkept'); gl.uniform4f(u.p, ...P(-1, 1), ...P(1, 1)); gl.uniform4f(u.q, ...P(-1, -1), ...P(1, -1)); gl.bindTexture(gl.TEXTURE_2D, kept.t); gl.bindVertexArray(T.none); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); } short = false; return true; }"""),
("close() { dead = true;","close() { dead = true; if (kept.t) gl.deleteTexture(kept.t); if (kept.f) gl.deleteFramebuffer(kept.f);"),
])
print('px47')
