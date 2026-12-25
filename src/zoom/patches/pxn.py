# python3 pxn.py MAP-ZOOM.js : a map never opens smaller than nothing, and never loses its own speed for good.
# Fault: opened upright on a phone with the panels open and then turned sideways, the panels' room was larger than the screen,
# so the scale became negative, log(negative) made the speed "not a number", and it stayed so until the page was opened again:
# no ready picture was ever used and every picture drew the whole map about three times.
import sys
f=sys.argv[1];s=open(f).read()
R=[("const homeAt = b => { const p = o.pad || [20, 20, 20, 20], q =","const homeAt = b => { const p = (o.pad || [20, 20, 20, 20]).slice(); for (const [i, room] of [[0, Hh], [1, W]]) { const n = p[i] + p[i + 2], most = room * .8; if (n > most) { p[i] *= most / n; p[i + 2] *= most / n; } } /* panels never take more than four fifths of the screen: the land needs some of it */ const q ="),
("speed = speed.map((s, i) => s * .5 + n[i] * .5); }","speed = speed.map((s, i) => { const z = s * .5 + n[i] * .5; return z - z === 0 ? z : 0; }); } /* one bad number must not stay for good */")]
for a,b in R:
    assert s.count(a)==1,(s.count(a),a[:50]);s=s.replace(a,b)
open(f,'w').write(s);print('ok',f)
