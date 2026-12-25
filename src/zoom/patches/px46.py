# hexagons, zooming out quickly: while the small ones no longer cover the screen, the nearest larger size that is all here lies under them, so the ground is never bare and no edge shows; and they fade without waiting. python3 px46.py MAP-LAYERS.js (after px45)
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("T.aim(v); T.ashore(true); if (S.blend < 1) S.blend =","""const soft_ = q => q * q * (3 - 2 * q), full_ = q => list(P, q, B).every(([x, y]) => { const t = have(P, q, x, y); if (!t || !t.g) return false; t.seen = frame; return fit(t); }), fades = S.was !== null && S.blend < 1 && S.now < S.was;
        if (S.under != null && !fades && !(dir <= 0 && !calm && !full_(S.now) && full_(S.under))) S.under = null; if (S.under == null && S.now !== null && dir < 0 && !full_(S.now)) for (let q = S.now - 1; q > S.now - 9; q--) if (full_(q)) { S.under = q; break; }
        T.aim(v); T.ashore(true); if (S.under != null) { if (fades) show(P, v, S.now, 1); if (S.under !== S.now) show(P, v, S.under, fades ? 1 - soft_(S.blend) : 1); more = true; } if (S.blend < 1) S.blend =""")
r("show(P, v, S.now, out_ ? soft(S.blend / .6) : 1);","if (S.under == null || !out_) show(P, v, S.now, out_ ? soft(S.blend / .6) : 1);")
r("out_ ? 1 - soft((S.blend - .3) / .7) : 1 - soft(S.blend))","out_ && S.under == null ? 1 - soft((S.blend - .3) / .7) : 1 - soft(S.blend))")
open(p,'w').write(s); print('px46')
