# pxn.py MAP-ZOOM.js : after pxm: level changes on the way out finish calmly
import sys
f=sys.argv[1];s=open(f).read()
# once the next picture out has fully taken over, the old one is gone for good (it came back for two pictures as a ghost, then left at once)
a="fading = shownSheet && shownSheet.b ? shownSheet : null; shownSheet = b;"
assert s.count(a)==1;s=s.replace(a,"fading = shownSheet && shownSheet.b && !(near_ && nearA > .85 && finest(near_) === finest(b) && finest(shownSheet) !== finest(b) && shownSheet.era === b.era) ? shownSheet : null; shownSheet = b;")
# in a quick zoom out the fade from small areas to counties has time to finish: it goes on after the kept picture gets smaller than the screen, from soft edges inward (it was over in two pictures)
for a,b in(("(g.out ? 1.001 : .53)","(g.out ? .72 : .53)"),("ease(Math.min(g.a, clamp(Math.log(z) / Math.log(1.4), 0, 1)))","Math.min(g.a, clamp(Math.log(z / .72) / Math.log(1.4 / .72), 0, 1))")):
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
open(f,'w').write(s);print('pxn')
