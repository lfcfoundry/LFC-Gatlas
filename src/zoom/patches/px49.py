# the copied Test results say on every line how many pictures came late. python3 px49.py PAGE.html
import sys
p=sys.argv[1]; s=open(p).read()
a="const line = o => `${Math.round(o.fps)} FPS, longest pause ${Math.round(o.pause)} ms,"
assert s.count(a)==1
s=s.replace(a,a+" late pictures ${o.late} of ${o.frames},"); open(p,'w').write(s); print('px49')
