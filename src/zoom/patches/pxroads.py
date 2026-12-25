# pxroads.py FOLDER VERSION : adds the highway switches to united-states-map.html (map-roads-VERSION.js beside the other files, the six highway files in data/DATA)
import sys,re,os
d,V=sys.argv[1:3];DATA=sys.argv[3] if len(sys.argv)>3 else 'highways'
S={"us-interstates":(860375,[6895,4729]),"us-us-highways":(1801377,[25594,6018]),"us-state-highways":(5164804,[117804,7958]),"us-interstates-overview":(49749,[4804,1390]),"us-us-highways-overview":(180868,[18684,2136]),"us-state-highways-overview":(715007,[117936,3528])}
import json
for n in ('united-states-map.html','v.html'):
    f=d+'/'+n
    if not os.path.exists(f): continue
    s=open(f).read()
    def r(a,b):
        global s
        assert s.count(a)==1,(n,s.count(a),a[:70]);s=s.replace(a,b)
    z='<script src="united-states-map/map-zoom-%s.js"></script>'%V
    r(z,z+'<script src="united-states-map/map-roads-%s.js"></script>'%V)
    r('const LIST = alone ? {} : {','const LIST = alone ? {} : {'+''.join('"%s.lfcg":%s,'%(k,json.dumps({'size':v[0],'index':v[1],'in':DATA+'/'},separators=(',',':'))) for k,v in S.items()))
    r("plugs: [hexField.plug]","plugs: [hexField.plug, roadPlug]")
    r("].map(n => [n, file(n)]), ['states', 'counties'","].map(n => [n, file(n)]), "+json.dumps([k+'.lfcg' for k in S]).replace('"',"'")+".map(n => [n, file(n)]), ['states', 'counties'")
    r("  for (const b of $('#kinds').children) b.onclick","  const roads = window.roads = mapRoads(m, { over: () => kind === 'hex' }), roadUi = window.roadUi = roadSwitches(roads, $('#figs'));\n  for (const b of $('#kinds').children) b.onclick")
    # hexagons cover the land, so the highways are laid over them
    a=s.index("window.setKind = async g =>");i=s.index("if (g === 'gravity') { const t = await trips()",a);s=s[:i]+"if (g === 'hex' && window.roads) roads.top(); "+s[i:]
    r("m.figure(window.key || 'people'); window.redress","m.figure(window.key || 'people'); window.redress") if False else None
    open(f,'w').write(s)
g=[x for x in os.listdir(d+'/united-states-map') if x.startswith('map-looks')][0];f=d+'/united-states-map/'+g;s=open(f).read();a="m.figure(window.key || 'people');";assert s.count(a)==1;open(f,'w').write(s.replace(a,a+" window.roadUi && roadUi.show();"))
print('ok')
