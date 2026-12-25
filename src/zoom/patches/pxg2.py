# the picture ground reads its pictures at full precision, like the rest of the map. python3 pxg.py MAP-GROUND.js
import sys,re
p=sys.argv[1]; s=open(p).read(); n=s.count("precision highp float;"); assert n>0; open(p,'w').write(s.replace("precision highp float;","precision highp float;precision highp sampler2D;")); print('pxg',n)
