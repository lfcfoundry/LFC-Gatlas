# python3 -I calm-zoom.py MAP-ZOOM.js PAGE.html : the owner's pick, "speed limit", for the + and - buttons and keys only. Changes both files in place
import sys
def rep(t,a,b):
    if t.count(a)!=1: raise SystemExit('the map has changed, nothing written: '+str(t.count(a))+' of '+a[:90])
    return t.replace(a,b)
z,h=sys.argv[1:3];t=open(z,encoding='utf8').read()
# a press of + or - starts softly, never grows or shrinks the map more than 3% in 1/60 second, and stops softly. A new press keeps the speed it has. Wheel, touchpad, pinch and double-click are as before
t=rep(t,"  const zoomTo = (x, y, q) => { fly = glide = null; flewIn = false; const z = clamp((to ? to.k : k) * q, k0 * .7, topK()); to = { k: z, sx: x, sy: y }; ask(); };",
"""  const zoomTo = (x, y, q, calm) => { const v = to && to.calm ? to.v : to || fly ? clamp(speed[2], -CALM, CALM) : 0; fly = glide = null; flewIn = false; const z = clamp((to ? to.k : k) * q, k0 * .7, topK()); to = { k: z, sx: x, sy: y, calm: !!calm, v: calm ? v : 0 }; ask(); };
  // + and -: a soft start and stop (a spring of 60 ms), at most 3% in 1/60 second. Worked out in steps of 1 ms, so that late pictures change nothing
  const CALM = Math.log(1.03) * .06, calmStep = dt => { let a = Math.log(k / to.k), v = to.v; for (let left = dt; left > 1e-9; left -= 1) { const h = Math.min(1, left), e = Math.exp(-h / 60), b = v + a / 60, c = a + b * h; let n = c * e, w = (b - c / 60) * e; if (Math.abs(n) < .0005 && Math.abs(w) < 1e-5) n = w = 0; const u = clamp(w, -CALM, CALM), d = n - a; if (u !== w || Math.abs(d) > CALM * h) n = a + clamp(d, -CALM * h, CALM * h); v = u; a = n; } to.v = v; return a || v ? to.k * Math.exp(a) : to.k; };""")
t=rep(t,"nk = Math.abs(Math.log(to.k / k)) < .002 ? to.k :","nk = to.calm ? calmStep(dt) : Math.abs(Math.log(to.k / k)) < .002 ? to.k :")
# a key held down repeats about 30 times a second: no more is added while more than one press is still to come, so the map stops soon after the key is let go
t=rep(t,"else if (e.key === '+' || e.key === '=') zoomTo(W / 2, Hh / 2, 1.8);","else if (e.repeat && '+=-'.includes(e.key) && to && Math.abs(Math.log(to.k / k)) > .6) ; else if (e.key === '+' || e.key === '=') zoomTo(W / 2, Hh / 2, 1.8, 1);")
t=rep(t,"zoomTo(W / 2, Hh / 2, 1 / 1.8);","zoomTo(W / 2, Hh / 2, 1 / 1.8, 1);")
p=open(h,encoding='utf8').read()
p=rep(p,"m.zoomTo(innerWidth / 2, innerHeight / 2, 1.8)","m.zoomTo(innerWidth / 2, innerHeight / 2, 1.8, 1)")
p=rep(p,"m.zoomTo(innerWidth / 2, innerHeight / 2, 1 / 1.8)","m.zoomTo(innerWidth / 2, innerHeight / 2, 1 / 1.8, 1)")
open(z,'w',encoding='utf8').write(t);open(h,'w',encoding='utf8').write(p)
