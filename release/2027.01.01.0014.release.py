# python3 -I release.py BASE_FOLDER OLD NEW OUT_FOLDER : map NEW from OLD (any version since 2150). Own tables are read in a helper; territories come over to ZIP areas quickly and without the Rose Island error
import sys,os,re,shutil
L,O,N,X=sys.argv[1:5];U='/united-states-map/';HERE=os.path.dirname(os.path.abspath(__file__))
def rep(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:80]);return t.replace(a,b)
keep=re.compile('in-between-([0-9.]+)')
def new(t):
    k=keep.findall(t);t=keep.sub('\0',t).replace(O,N)
    for q in k:t=t.replace('\0','in-between-'+q,1)
    return t
shutil.rmtree(X,ignore_errors=True);os.makedirs(X+U)
for n in sorted(os.listdir(L+U)):
    if n in('data','modules'): shutil.copytree(L+U+n,X+U+n)
    elif O in n:(shutil.copytree if os.path.isdir(L+U+n) else shutil.copyfile)(L+U+n,X+U+n.replace(O,N))
for d,_,fs in os.walk(X+U):
    for f in fs:
        if f.endswith(('.js','.json')):
            q=d+'/'+f;t=open(q,encoding='utf8').read()
            if O in t:open(q,'w',encoding='utf8').write(new(t))
for f in sorted(os.listdir(HERE+'/own')):shutil.copyfile(HERE+'/own/'+f,X+U+'own-data-'+N+'/'+f)
os.makedirs(X+U+'modules/territory-0.9.1',exist_ok=True);shutil.copyfile(HERE+'/terr/module.js',X+U+'modules/territory-0.9.1/module.js')
t=new(open(L+'/united-states-map.html',encoding='utf8').read())
t=rep(t,'"name":"Territory builder","version":"0.9.0"','"name":"Territory builder","version":"0.9.1"');t=rep(t,'modules/territory-0.9.0/','modules/territory-0.9.1/')
open(X+'/united-states-map.html','w',encoding='utf8').write(t);print('made',N)
