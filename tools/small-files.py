# puts the smaller state, county, tract, block group, dots and hexagon files into a packed LFC-Gatlas page.
# python3 small-files.py PAGE.html DATA-FOLDER        (the page needs the reader geo2.js + geo2.wasm from lfcp-geo-2026.12.23/points-2026.12.25/)
# The new files go to DATA-FOLDER/2026.12.25.0018/, so the old ones stay as they are for the older pages that read them.
# Reads maps.json for sizes and index places, sources.json for checksums. Stops if anything doesn't fit.
import sys,json,re,hashlib,os,urllib.request as U
# the new data files and the lists they are checked against are fetched by tools/get-data.sh into data/new/
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','new')
g=lambda n:open(os.path.join(D,n.split('?')[0]),'rb').read();page,data=sys.argv[1:3]
V='2026.12.25.0018/';os.makedirs(os.path.join(data,V),exist_ok=True)
M=json.loads(g('maps.json'))['files'];S=json.loads(g('sources.json'))['files'];s=open(page,encoding='utf-8').read()
for k in('states','counties','tracts','block-groups'):
    n=f'us-{k}.lfcg';b=g(n+'?v=%d'%M[n]['size']);assert len(b)==M[n]['size'] and hashlib.sha256(b).hexdigest()==S[n]['sha256'],n
    r=re.compile(re.escape(json.dumps(n))+r':\{[^}]*\}');assert len(r.findall(s))==1,n
    s=r.sub(lambda m:json.dumps(n)+':'+json.dumps({**M[n],'in':V},separators=(',',':')),s);open(os.path.join(data,V,n),'wb').write(b);print(n,len(b))
P=D+'/'
for n,h in(('us-dots.lfcp','4c64793f8c31e13737d1348e8dcbd138848980a98b7ee9c266f383d841dc9086'),('us-hexagons.lfcp','3f86cfb551adf03d4ef87286eea4ce77d212e0d9cd55de6c8fbad4e13847444b')):
    b=open(P+n,'rb').read();assert hashlib.sha256(b).hexdigest()==h,n;r=re.compile(re.escape(json.dumps(n))+r':\{[^}]*\}');assert len(r.findall(s))==1,n
    s=r.sub(lambda m:json.dumps(n)+':'+json.dumps({'size':len(b),'in':V},separators=(',',':')),s);open(os.path.join(data,V,n),'wb').write(b);print(n,len(b))
a='{ url: at(n), ...LIST[n] }';assert s.count(a)==1;s=s.replace(a,"{ url: at((LIST[n]?.in || '') + n), ...LIST[n] }")
open(page,'w',encoding='utf-8').write(s)
