# south of the equator (American Samoa) a spot on the screen now turns back into the right place on the ground
import sys
d=sys.argv[1]; s=open(d).read(); a='Math.atan2(X, Y) / n / D'; assert s.count(a)==1
s=s.replace(a,'Math.atan2(X * Math.sign(n), Y * Math.sign(n)) / n / D'); open(d,'w').write(s); print('px16')
