# small smoothing buffers: python3 px8.py web/us/map-zoom.js (after px7). Drawing ahead is smoothed in bands of the sheet instead of in two buffers as large as a whole sheet
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("const pot = (n, size, rough) => { const [w, h] = size || sheetSize(); let p = pots[n]; if (p && p.w === w && p.h === h) return p;",
  "const BAND = 512, bandSize = tall => { const [w, h] = sheetSize(); return tall ? [Math.min(w, BAND), h] : [w, Math.min(h, BAND)]; };\n  const pot = (n, size, rough, cut) => { const [w, h] = size || bandSize(false); let p = pots[n]; if (p && p.w === w && p.h === h && (!cut || p.cut)) return p;")
r("p = pots[n] = { w, h, f: gl.createFramebuffer(), r: [] };","p = pots[n] = { w, h, cut, f: gl.createFramebuffer(), r: [] };")
r("[gl.DEPTH24_STENCIL8, gl.DEPTH_STENCIL_ATTACHMENT]]) {","[gl.DEPTH24_STENCIL8, gl.DEPTH_STENCIL_ATTACHMENT]]) { if (f !== gl.RGBA8 && !cut) continue; /* the cut-out part is only needed while a place is pinned */")
# a rectangle of a sheet is drawn in bands: long ones lying down, tall ones standing up. A quick new sheet is drawn in place, in one go
r("for (let Y = Math.floor(r[1] / p.ph) * p.ph; Y < r[3]; Y += p.ph) for (let X = Math.floor(r[0] / p.pw) * p.pw; X < r[2]; X += p.pw) { const a = [Math.max(r[0], X), Math.max(r[1], Y), Math.min(r[2], X + p.pw), Math.min(r[3], Y + p.ph)], v = viewOf(p, a), at",
  "const place = soften && !p.b && !pin.size, tall = r[2] - r[0] <= BAND, BW = tall || place ? p.pw : p.pw, BH = tall || place ? p.ph : BAND; for (let Y = Math.floor(r[1] / p.ph) * p.ph; Y < r[3]; Y += p.ph) for (let X = Math.floor(r[0] / p.pw) * p.pw; X < r[2]; X += p.pw) for (let y0 = Math.max(r[1], Y), y1 = Math.min(r[3], Y + p.ph); y0 < y1; y0 += BH) { const a = [Math.max(r[0], X), y0, Math.min(r[2], X + p.pw), Math.min(y1, y0 + BH)], v = viewOf(p, a), at")
r("BW = tall || place ? p.pw : p.pw, ","")
r("return { p, r, list, i: 0, grow: b, cells, era }; };","return { p, r, list, i: 0, grow: b, cells, era, tall, place }; };")
r("t = j.rough ? p.b || pin.size ? pot(3, null, true) : p : pot(n);","cut = pin.size > 0, t = j.place || j.rough && !p.b && !cut ? p : j.rough ? pot(j.tall ? 5 : 3, bandSize(j.tall), true, cut) : pot(j.tall ? n + 6 : n, bandSize(j.tall), false, cut);")
r("SZ = [a[2], a[3]]; gl.viewport(...a); gl.scissor(...a);","SZ = [a[2], a[3]]; const b = t === p ? a : [0, 0, a[2], a[3]]; gl.viewport(...b); gl.scissor(...b);")
i=s.index("else if (t !== p) { gl.bindFramebuffer(gl.READ_FRAMEBUFFER, t.f);"); e="gl.bindFramebuffer(gl.FRAMEBUFFER, t.f); } }"; j=s.index(e,i)+len(e)
s=s[:i]+"""else if (t !== p) { const w = a[2], h = a[3], x = a[0], y = a[1], all = t.cut ? [gl.COLOR_ATTACHMENT0, gl.DEPTH_STENCIL_ATTACHMENT] : [gl.COLOR_ATTACHMENT0]; gl.bindFramebuffer(gl.READ_FRAMEBUFFER, t.f); if (t.many) { gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, t.g); gl.blitFramebuffer(0, 0, w, h, 0, 0, w, h, gl.COLOR_BUFFER_BIT, gl.NEAREST); gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER, all); gl.bindFramebuffer(gl.READ_FRAMEBUFFER, t.g); } /* smoothing and copying are kept apart: Chromium can copy more than the rectangle when it does both at once. What was copied is given up, so a phone need not keep it */ gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, p.f); gl.scissor(x, y, w, h); gl.blitFramebuffer(0, 0, w, h, x, y, x + w, y + h, gl.COLOR_BUFFER_BIT, gl.NEAREST); gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER, t.many ? [gl.COLOR_ATTACHMENT0] : all); gl.bindFramebuffer(gl.FRAMEBUFFER, t.f); } }"""+s[j:]
r("? pot(2, [cv.width, cv.height]) : null","? pot(2, [cv.width, cv.height], false, pin.size > 0) : null")
# above two dots per point the borders and patterns smooth themselves, so the four-sample buffer adds nothing the eye can find (99.8% the same dots at rest)
r("o.smooth !== false && w * h < 7e6","o.smooth !== false && !(R * res > 2 && n !== 2) && w * h < 7e6")
# so there is also nothing to draw a second time once the map rests
r("if (j.rough) p.rough = (p.rough || []).concat([j.r]);","if (j.rough && !(R * res > 2)) p.rough = (p.rough || []).concat([j.r]);")
open(dst,'w').write(s); print('px8')
