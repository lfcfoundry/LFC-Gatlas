# python3 pxz.py MAP-ZOOM.js (after pxy.py): stripes, crosses and dots keep their places while the map zooms. Every second one fades in as the map grows, instead of all of them jumping to a new spacing at once.
import sys
f=sys.argv[1];s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
r("e=abs(fract(r)-.5)*B.y;float x=B.x<1.5?e.y:B.x<2.5?min(e.x,e.y):length(e),a=clamp(B.z*.5+.5-x,0.,1.)*I.a*c.a;","e=abs(fract(r+.5)-.5)*B.y,h=.5*B.y-e;/* e: to the lasting ones, h: to the ones between, B.w strong */float t=B.z*.5+.5,a;if(B.x<1.5)a=max(clamp(t-e.y,0.,1.),B.w*clamp(t-h.y,0.,1.));else if(B.x<2.5)a=max(clamp(t-min(e.x,e.y),0.,1.),B.w*clamp(t-min(h.x,h.y),0.,1.));else a=max(clamp(t-length(e),0.,1.),B.w*clamp(t-min(length(h),min(length(vec2(e.x,h.y)),length(vec2(h.x,e.y)))),0.,1.));a*=I.a*c.a;")
r("(t.thick || 1) * R * res, 0);","(t.thick || 1) * R * res, between);")
r("const P = (ex, ey) =>","const lz = Math.log2(z), part = clamp((lz - Math.round(Math.round(lz * 256) / 256)) * 2, 0, 1), between = part * part * (3 - 2 * part); const P = (ex, ey) =>")
open(f,'w').write(s);print('ok',f)
# the ones that fade in make the pattern denser on average, so the lasting ones stand a fifth further apart
s=open(f).read();r("gap = (t.gap || 8) * g1, w = (t.angle","gap = (t.gap || 8) * 1.2 * g1, w = (t.angle");open(f,'w').write(s)
