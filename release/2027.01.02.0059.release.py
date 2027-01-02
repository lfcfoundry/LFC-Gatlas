# python3 -I release.py BASE_FOLDER OLD NEW OUT_FOLDER : gentler + and - buttons. OLD: 2027.01.02.0050 or a later version whose zoom lines are the same
# calm-zoom.py, which this runs, is kept in src/zoom
import sys,os,re,shutil,subprocess
L,O,N,X=sys.argv[1:5];U='/united-states-map/';H=os.path.dirname(os.path.abspath(__file__))
keep=re.compile('in-between-([0-9.]+)')
def new(t):
    k=keep.findall(t);t=keep.sub('\0',t).replace(O,N)
    for q in k:t=t.replace('\0','in-between-'+q,1)
    return t
shutil.rmtree(X,ignore_errors=True);os.makedirs(X+U)
for n in sorted(os.listdir(L+U)):
    if O in n:(shutil.copytree if os.path.isdir(L+U+n) else shutil.copyfile)(L+U+n,X+U+n.replace(O,N))
for d,_,fs in os.walk(X+U):
    for f in fs:
        if f.endswith(('.js','.json')):
            q=d+'/'+f;t=open(q,encoding='utf8').read()
            if O in t:open(q,'w',encoding='utf8').write(new(t))
t=open(L+'/united-states-map.html',encoding='utf8').read();open(X+'/united-states-map.html','w',encoding='utf8').write(new(t))
subprocess.run([sys.executable,'-I',H+'/calm-zoom.py',X+U+'map-zoom-'+N+'.js',X+'/united-states-map.html'],check=True);print('made',N)
