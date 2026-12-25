# pxq.py map-zoom.js: changing the look. 1) never show the look before last again 2) names change color together with the map, not before it 3) a look changed while moving melts too
import sys
f=sys.argv[1];s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# among outdated pictures the newest wins (they all scored the same, so the oldest one came back)
r('s = c + (p.era === era ? 0 : 20)','s = c + (p.era === era ? 0 : 29 - 9 / (1 + era - p.era))')
# names wait until the new colors are half in, at most 1.5 seconds
r('era++; if (calmOn) restyle(); else {','era++; if (calmOn) wordWait = performance.now(); else {')
r('let more = false; if (!wordSig) restyle();','let more = false; if (!wordSig) { restyle(); wordWait = 0; } else if (wordWait) { if (!bare && now - wordWait < 1500 && (shownSheet && shownSheet.b && shownSheet.era !== era || fading && fading.era !== era && blend < .5)) more = true; else { restyle(); wordWait = 0; m.relay = 1; } }')
r("wordSig = '', waitList","wordSig = '', wordWait = 0, waitList")
# changed while moving: melt from a copy of the screen, since the old picture stops covering the screen a moment later
r('shownSheet.era === b.era && finest(shownSheet) !== finest(b) &&','(shownSheet.era === b.era ? finest(shownSheet) !== finest(b) : act_()) &&')
# the same when nothing of the new look is ready yet and this picture has to be drawn live
r('m.real = (m.real || 0) + 1; shownSheet = fading = null;','m.real = (m.real || 0) + 1; if (shownSheet && shownSheet.b && shownSheet.era !== era && act() && !melting) { keepOld(shownSheet); gl.bindFramebuffer(gl.FRAMEBUFFER, onto_); gl.viewport(0, 0, cv.width, cv.height); aim(view()); begin(); } shownSheet = fading = null;')
open(f,'w').write(s)
