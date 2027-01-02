# python3 -I release.py BASE_FOLDER OLD NEW OUT_FOLDER : big tables in "Your data" load in about half the time. OLD: 2027.01.01.2359, or any later version with the same three own-data files
# own/ beside this file held the five own-data files that are now in src/own-data
import sys,os,re,shutil
L,O,N,X=sys.argv[1:5];U='/united-states-map/';H=os.path.dirname(os.path.abspath(__file__));import hashlib
WAS={'geo-join.js':'da238079eb99571ed48be685377acc4b3050bcf4953eaee4142317ea7747df55','own-data.js':'2cc98417096f021cc6193c806151833b847ab2677e7a20faad37a44f6e443c4f','own-data-job.js':'ea68b865acf9a1b4f0fe71de7011d61328a420ed9c28837949ab2c6842a92484'}
for n,h in WAS.items():assert hashlib.sha256(open(L+U+'own-data-'+O+'/'+n,'rb').read()).hexdigest()==h,n+' is not the file this change was made for'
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
for f in sorted(os.listdir(H+'/own')):shutil.copyfile(H+'/own/'+f,X+U+'own-data-'+N+'/'+f)
t=open(L+'/united-states-map.html',encoding='utf8').read();open(X+'/united-states-map.html','w',encoding='utf8').write(new(t));print('made',N)
