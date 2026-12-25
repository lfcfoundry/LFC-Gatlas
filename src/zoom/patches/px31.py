# px31.py MAP-ZOOM.JS, after pxq: in a quick zoom out, small areas still in the picture melt into counties even when another melt had begun (before: all at once in one picture)
import sys
p=sys.argv[1]; s=open(p).read(); a="if (shownSheet && shownSheet.b && !(melting && (melting.hold > 0 || melting.out)) &&"; assert s.count(a)==1
s=s.replace(a,"if (shownSheet && shownSheet.b && !(melting && (melting.hold > 0 || melting.out && finest(shownSheet) <= finest(b))) &&")
a="if (shownSheet && shownSheet.b && shownSheet.era !== era && act() && !melting) {"; assert s.count(a)==1
s=s.replace(a,"if (shownSheet && shownSheet.b && act() && (shownSheet.era !== era ? !melting : speed[2] < -2e-4 && finest(shownSheet) > topW && !(melting && melting.hold > 0))) {")
open(p,'w').write(s)
