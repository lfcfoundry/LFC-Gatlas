# pxq2.py map-zoom.js, after pxq and px29: names change color halfway through the melt of a look change, not at its start
import sys
f=sys.argv[1];s=open(f).read();a="|| fading && fading.era !== era && blend < .5)";assert s.count(a)==1
open(f,'w').write(s.replace(a,"|| fading && fading.era !== era && blend < .5 || melting && !melting.out && melting.a > .5)"))
