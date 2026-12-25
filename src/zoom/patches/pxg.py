# the question whether graphics memory was refused waits until the map rests: python3 pxg.py web/us/map-zoom.js (last)
# In Firefox gl.getError() stops the page until the graphics side has answered everything before it: 33 to 160 ms in the middle of a zoom. Eight seconds of movement without a break is the limit
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("  const proof = () => { asking_ = 0; if (gl.isContextLost()) return;","  let held_ = 0, moved_ = -1e9; const proof = () => { asking_ = 0; if (gl.isContextLost()) return; const t_ = performance.now(); if (moving || to || fly || glide) moved_ = t_; if ((fence || unsure) && t_ - moved_ < 250) { held_ ||= t_; if (t_ - held_ < 8000) { asking_ = setTimeout(proof, 120); return; } } held_ = 0;")
open(dst,'w').write(s); print('pxg')
