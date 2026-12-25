# pxhexfast.py FOLDER VERSION : hills are not drawn under a layer that hides the land (hexagons, terraces, ridgelines); highways over such a layer are redrawn less often while zooming
import sys
d,V=sys.argv[1:3];u=d+'/united-states-map/'
def ed(f,rs):
    s=open(f).read()
    for a,b in rs: assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w').write(s)
ed(u+'map-zoom-%s.js'%V,[("get S() { return S; }, KM,","get S() { return S; }, /* a layer paints over all the land */ get bare() { return !!bare; }, KM,")])
ed(u+'map-ground-%s.js'%V,[("if (!(S.relief * f > .01)","if (T.bare || !(S.relief * f > .01)")])
ed(u+'map-roads-%s.js'%V,[("kept.k / v.k > 1.16 || v.k / kept.k > 1.16","kept.k / v.k > 1.28 || v.k / kept.k > 1.28")])
