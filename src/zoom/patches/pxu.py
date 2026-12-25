# pxu.py MAP-ZOOM.JS: zooming out, a level that is no longer on screen does not melt out a second time (the county flash at the end of a quick zoom out)
import sys
p=sys.argv[1]; s=open(p).read()
a="const giveUp = l => { if (near_"
assert s.count(a)==1
s=s.replace(a,"const giveUp = l => { if (shownAt >= 0 && shownAt < l.i || near_")
open(p,'w').write(s)
