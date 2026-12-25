# smoother zooms: names are sorted again at most every 60 ms, and a full sheet of names is not read back and sent whole. python3 px11.py web/us/map-zoom.js (after px10)
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("|| laidK / k > 1.15)","|| laidK / k > 1.15 && now - laid > 60)")
r("for (const t of tags) t.s = null; dirty = [0, AT, 0, AT]; }","for (const t of tags) t.s = null; dirty = null; }")
# while the map moves, the graphics side is asked about memory once a second at most
r("asking_ = setTimeout(proof, 250); };\n  const proof","asking_ = setTimeout(proof, moving ? 1000 : 250); };\n  const proof")
# a sharp screen needs far more room for its names: on the owner's phone one zoom filled the sheet over and over, and each time every name was written again
r("  const AT = 2048, sheet = document.createElement('canvas'); sheet.width = sheet.height = AT;","  const AT = 2048, fine = (window.devicePixelRatio || 1) >= 1.75, AH = fine ? 4096 : 2048, sheet = document.createElement('canvas'); let wiped = 0; sheet.width = AT; sheet.height = AH;")
r("if (penY + h > AT) { sprites.clear(); ctx.clearRect(0, 0, AT, AT);","if (penY + h > AH) { wiped = performance.now(); m.wiped = (m.wiped || 0) + 1; sprites.clear(); ctx.clearRect(0, 0, AT, AH);")
r("sprites.clear(); ctx.clearRect(0, 0, AT, AT);","sprites.clear(); ctx.clearRect(0, 0, AT, AH);")
r("gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, AT, AT)","gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, AT, AH)")
s=s.replace("Math.min(AT, b)","Math.min(AH, b)")
r("(s.y + b * s.h) / AT","(s.y + b * s.h) / AH")
r("const G = .7, GW","const G = fine ? .4 : .7, GW")
r("performance.now() - t0 > 4, s = late","(performance.now() - t0 > 4 || t0 - wiped < 100), s = late")
open(dst,'w').write(s); print('px11')
