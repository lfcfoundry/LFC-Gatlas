# python3 -I release.py BASE_FOLDER OLD NEW OUT_FOLDER : ZIP codes in "Your data" go to the right counties (PATCH.py and us-zip-counties.json beside this file)
import sys,os,re,shutil,subprocess
L,O,N,X=sys.argv[1:5];U='/united-states-map/';H=os.path.dirname(os.path.abspath(__file__))
keep=re.compile('in-between-([0-9.]+)')
def new(t):
    k=keep.findall(t);t=keep.sub('\0',t).replace(O,N)
    for q in k:t=t.replace('\0','in-between-'+q,1)
    return t
shutil.rmtree(X,ignore_errors=True);os.makedirs(X+U)
for n in sorted(os.listdir(L+U)):
    if n in ('data','modules'): shutil.copytree(L+U+n,X+U+n)
    elif O in n:(shutil.copytree if os.path.isdir(L+U+n) else shutil.copyfile)(L+U+n,X+U+n.replace(O,N))
for d,_,fs in os.walk(X+U):
    for f in fs:
        if f.endswith(('.js','.json')) and '/modules' not in d:
            q=d+'/'+f;t=open(q,encoding='utf8').read()
            if O in t:open(q,'w',encoding='utf8').write(new(t))
own=X+U+'own-data-'+N
subprocess.run([sys.executable,'-I',H+'/PATCH.py',own],check=True);shutil.copyfile(H+'/us-zip-counties.json',own+'/us-zip-counties.json')
t=open(L+'/united-states-map.html',encoding='utf8').read();open(X+'/united-states-map.html','w',encoding='utf8').write(new(t));print('made',N)
