# pg1c.py FOLDER VERSION : turns a packed map that has pg1.py into one with pg1b.py (limits what border tables send in one picture)
import re,sys
f=sys.argv[1]+'/united-states-map/map-zoom-%s.js'%sys.argv[2];s=open(f).read()
D='/mnt/project-files/maps-module/grow-2026.12.24/fix-hitches-2026.12.25/'
def job(p):
    t=[l for l in open(p).read().split('\n') if 'const edgeJob' in l];assert len(t)==1;return t[0].strip()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
r(job(D+'pg1.py'),job(D+'pg1b.py'));r("room -= p.w ? 5e4 + (performance.now() - tg) * 2.5e5 :","room -= p.w ? 5e4 + (p.x || 0) + (performance.now() - tg) * 2.5e5 :")
assert 'edgeBytes' in s;open(f,'w').write(s);print('pg1b in')
