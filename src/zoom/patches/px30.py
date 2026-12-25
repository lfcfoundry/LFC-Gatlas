# px30.py MAP-ZOOM.JS: at rest, no more than 200 thousand corners go to the graphics side per picture (was 500 thousand), so a hand that grabs the map does not wait behind them
import sys
p=sys.argv[1]; s=open(p).read(); a="(gap > 45 ? .75 : gap < 28 ? 1.25 : 1), 3e4, 5e5)"; assert s.count(a)==1
open(p,'w').write(s.replace(a,a.replace('5e5','2e5')))
