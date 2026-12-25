# packs the United States map for a website: python3 pubus.py VERSION -> web/pub/united-states-map.html and web/pub/united-states-map/
import re,os,sys,shutil,json
V=sys.argv[1]; D='web/pub/united-states-map/'; W='web/us/'
shutil.rmtree(D,ignore_errors=True); os.makedirs(D+'data')
s=open(W+'us.html').read().replace('@@VERSION@@',V)
js=[('../styles/map-styles.js','web/styles/map-styles.js'),('../styles/earcut.min.js','web/styles/earcut.min.js'),('../geo/geo2.js','web/geo/geo2.js'),('../geo/geo2.wasm','web/geo/geo2.wasm')]+[(n,W+n) for n in('map-layers.js','map-groups.js','map-sides.js','map-measure.js','map-zoom.js','map-ground.js','map-looks.js','us-gravity.json','us-towns.json')]
for ref,path in js:
    b=os.path.basename(path); a,e=(b[:-7],'.min.js') if b.endswith('.min.js') else os.path.splitext(b); new=f'{a}-{V}{e}'
    n=s.count("'"+ref+"'")+s.count('"'+ref+'"'); assert n,ref
    s=s.replace("'"+ref+"'","'united-states-map/"+new+"'").replace('"'+ref+'"','"united-states-map/'+new+'"'); shutil.copy(path,D+new)
assert "'../geo/maps/'" in s; s=s.replace("'../geo/maps/'","'united-states-map/data/'")
data=['us-states.lfcg','us-counties.lfcg','us-tracts.lfcg','us-block-groups.lfcg','us-cities.lfcp','us-hexagons.lfcp','us-dots.lfcp']+[f'us-hexagons-{w}.bin' for w in('17-a','17-b','24-a','24-b','24-c')]+[f'us-{t}-{l}.lfcp' for t in('survey','urban') for l in('states','counties','tracts','block-groups')]
for f in data: shutil.copy('web/geo/maps/'+f,D+'data/'+f)
for f in('ground-hills.webp','ground-lines.webp','ground-parts-hills.webp','ground-parts-lines.webp','ground.json'): b,e=os.path.splitext(f); shutil.copy(W+f,D+f'{b}-{V}{e}') # the looks' pictures, fetched only when a look is tapped
a="BLOCKS = '../geo/maps/us-blocks/'"; assert s.count(a)==1; s=s.replace(a,"BLOCKS = 'https://lfcfoundry.github.io/geo-blocks/'")
if os.environ.get('BLOCKS')!='1': # census blocks stay out until the moving map is proven on a phone
    a='listed = alone ? null : fetch('; assert s.count(a)==1; s=s.replace(a,'listed = 1 ? null : fetch(')
a="JSON.parse(await text(at('maps.json'))).files"; assert s.count(a)==1; s=s.replace(a,json.dumps({k:v for k,v in json.load(open('web/geo/maps/maps.json'))['files'].items() if k in data},separators=(',',':')))
# towns come through the src() helper, so they must be told where they live
L=open('earcut-LICENSE.txt').read()
s=s.replace('<meta charset="utf-8">','<meta charset="utf-8"><meta name="robots" content="noindex"><!--\nCopyright (c) 2026 LFC Foundry. MIT License.\nShapes, counts and commuting: U.S. Census Bureau (public domain).\nHills: Shaded Relief by Tom Patterson, and neighbor countries: Natural Earth (public domain).\nShapes are cut with earcut:\n'+L+'-->',1)
import base64 # the owner's icon: the hexagon country of the opening animation
I='web/us/icon/'; shutil.copy(I+'map-icon-square-180.png',D+f'icon-180-{V}.png'); shutil.copy(I+'map-icon-192.png',D+f'icon-192-{V}.png')
s=s.replace('<title>','<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,'+base64.b64encode(open(I+'map-icon-small.svg','rb').read()).decode()+f'"><link rel="icon" type="image/png" sizes="192x192" href="united-states-map/icon-192-{V}.png"><link rel="apple-touch-icon" href="united-states-map/icon-180-{V}.png"><title>',1)
open('web/pub/united-states-map.html','w').write(s)
print(V,sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(D) for f in fs)/1e6,'MB; ../ left:',re.findall(r"\.\./[a-z/.\-0-9]+",s))
