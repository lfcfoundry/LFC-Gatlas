# python3 -I release.py BASE_FOLDER MODULES_FOLDER OLD NEW OUT_FOLDER : map NEW from OLD. City lights shine about 20% brighter
import sys,os,re,shutil,hashlib
L,MD,O,N,X=sys.argv[1:6];U='/united-states-map/';HERE=os.path.dirname(os.path.abspath(__file__))
def rep(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:80]);return t.replace(a,b)
keep=re.compile('in-between-([0-9.]+)')
def new(t):
    k=keep.findall(t);t=keep.sub('\0',t).replace(O,N)
    for q in k:t=t.replace('\0','in-between-'+q,1)
    return t
shutil.rmtree(X,ignore_errors=True);os.makedirs(X+U)
for n in sorted(os.listdir(L+U)):
    if n=='data': shutil.copytree(L+U+n,X+U+n)
    elif O in n:(shutil.copytree if os.path.isdir(L+U+n) else shutil.copyfile)(L+U+n,X+U+n.replace(O,N))
for d,_,fs in os.walk(X+U):
    for f in fs:
        if f.endswith(('.js','.json')):
            q=d+'/'+f;t=open(q,encoding='utf8').read()
            if O in t:open(q,'w',encoding='utf8').write(new(t))
if os.path.isdir(L+U+'modules'): shutil.copytree(L+U+'modules',X+U+'modules')
# the new drawing of the lights, and City lights 1.0.2 that uses it
b=open(HERE+'/lights.js','rb').read();lights='lights-'+hashlib.sha256(b).hexdigest()[:8]+'.js'
os.makedirs(X+U+'modules/shared',exist_ok=True);open(X+U+'modules/shared/'+lights,'wb').write(b)
t=open(MD+'/city-lights-1.0.1/module.js',encoding='utf8').read();os.makedirs(X+U+'modules/city-lights-1.0.2')
open(X+U+'modules/city-lights-1.0.2/module.js','w',encoding='utf8').write(rep(t,"version: '1.0.1'","version: '1.0.2'"))
t=new(open(L+'/united-states-map.html',encoding='utf8').read())
t=rep(t,'lights-ebab6986.js',lights);t=rep(t,'"name":"City lights","version":"1.0.1"','"name":"City lights","version":"1.0.2"');t=rep(t,'modules/city-lights-1.0.1/','modules/city-lights-1.0.2/')
open(X+'/united-states-map.html','w',encoding='utf8').write(t);print('made',N,lights)
