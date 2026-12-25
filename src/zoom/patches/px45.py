# hexagons: a change of three or more sizes at once (small ones that come in late, or a very quick zoom) melts too; it used to take over in one picture. The new size is drawn full, the old one fades out on top of it, so pieces that are missing never show the ground. python3 px45.py MAP-LAYERS.js
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("if (Math.abs(S.now - to) <= 2) { S.was = S.now; S.blend = 0; } else S.was = null;","S.far = Math.abs(S.now - to) > 2; if (S.now - to <= 5) { S.was = S.now; S.blend = 0; } else S.was = null;")
r("if (S.was !== null && S.blend < 1) { show(P, v, S.was,","if (S.was !== null && S.far) { show(P, v, S.now, 1); if (S.blend < 1) { show(P, v, S.was, 1 - soft(S.blend)); more = true; } } else { if (S.was !== null && S.blend < 1) { show(P, v, S.was,")
r("show(P, v, S.now, S.was !== null ? e : 1); T.ashore(false);","show(P, v, S.now, S.was !== null ? e : 1); } T.ashore(false);")
# zooming out the small ones leave the empty ground between them bare: the big ones come up softly there too, instead of filling it in one picture
r("S.far) { show(P, v, S.now, 1); if (S.blend < 1) { show(P, v, S.was, 1 - soft(S.blend)); more = true; } }","S.far) { const out_ = S.now < S.was && S.blend < 1; show(P, v, S.now, out_ ? soft(S.blend / .6) : 1); if (S.blend < 1) { show(P, v, S.was, out_ ? 1 - soft((S.blend - .3) / .7) : 1 - soft(S.blend)); more = true; } }")
open(p,'w').write(s); print('px45')
