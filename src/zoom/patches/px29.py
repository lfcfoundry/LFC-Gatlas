# px29.py MAP-ZOOM.JS: with patterns on (Styles), every change to the next ready picture is a short fade, because the pattern changes size; and the picture fading in on the way out is not thrown away
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
sub("fading = shownSheet && shownSheet.b ? shownSheet : null; shownSheet = b; blend = fading ? 0 : 1; }",
"else if (shownSheet && shownSheet.b && dressed() && shownSheet.era === b.era && Math.abs(Math.log(b.k / shownSheet.k)) > .1 && !(melting && (melting.hold > 0 || melting.out)) && !(near_ && finest(near_) === finest(b) && nearA > .85)) { keepOld(shownSheet, false); gl.bindFramebuffer(gl.FRAMEBUFFER, onto_); gl.viewport(0, 0, cv.width, cv.height); aim(view()); begin(); quilt = melting ? 1 : 0; } fading = shownSheet && shownSheet.b ? shownSheet : null; shownSheet = b; blend = fading && !quilt ? 0 : 1; quilt = 0; }")
sub("let shownAt = -1; const back_","let quilt = 0, shownAt = -1; const back_")
sub("const d = p => p === main || p === shownSheet || p === fading","const d = p => p === main || p === shownSheet || p === near_ || p === fading")
sub("for (const p of sheets) if (p.b && p !== shownSheet && (window.EVEN === 0 || p.trip === -trip_) && p.era === era && p.k < (raw_ ? k : shownSheet.k) * .98 && k / p.k < 2.6 && (!job || job.p !== p) && holds(p.b, rectOf(v, p.k, p.a), 2)",
"for (const p of sheets) if (p.b && p !== shownSheet && (window.EVEN === 0 || p.trip === -trip_) && p.era === era && p.k < (raw_ ? k : shownSheet.k) * .98 && k / p.k < 2.6 && (!job || job.p !== p) && holds(p.b, rectOf(v, p.k, p.a), p === near_ ? cv.width * .12 : 2)")
# the old picture is already in the melt, so it must not be drawn again at full strength under it (found by the thread that films the map)
sub("if (melting && had) melting.a = Math.min(melting.a, 1 - had);","quilt = melting ? 1 : 0; if (melting && had) melting.a = Math.min(melting.a, 1 - had);")
open(p,'w').write(s)
