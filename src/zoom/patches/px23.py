# the next picture holds the whole way the screen will take while it serves, not only the end of it. After px21/px22: python3 px23.py web/us/map-zoom.js
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("low = limitK(z / REACH), q = newSheet(z, a.x, a.y), b = rectOf(V(low, a.x, a.y, q.a), z, q.a), gx","low = limitK(z / REACH), q = newSheet(z, a.x, a.y), b = rectOf(V(low, a.x, a.y, q.a), z, q.a), T0 = Math.max(0, due - performance.now()), T1 = Math.log(inn ? Math.max(1, z * EASE / k) : k / z * REACH) / Math.abs(s); for (let i = 0; i < 5; i++) { const t = T0 + (T1 - T0) * i / 5, e = where(t), K = Math.max(low, limitK(k * Math.exp(s * t))); if (T1 <= T0) break; const c = rectOf(V(K, e.x, e.y, q.a), z, q.a), d = [Math.min(b[0], c[0]), Math.min(b[1], c[1]), Math.max(b[2], c[2]), Math.max(b[3], c[3])]; if (d[2] - d[0] > q.pw - 4 || d[3] - d[1] > q.ph - 4) break; b[0] = d[0]; b[1] = d[1]; b[2] = d[2]; b[3] = d[3]; } const gx")
open(dst,'w').write(s); print('px23')
