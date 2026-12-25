# exb.py FOLDER VERSION : census blocks on (owner's yes, 12:33 PM 12.25). pxb.py without its last part (px48.py is the same with zooms left alone), pieces of 500, the switch on
import sys,subprocess,os
P=os.path.dirname(os.path.abspath(__file__))
r,v=sys.argv[1:];m=f"{r}/united-states-map/map-zoom-{v}.js"
s=open(os.path.join(P,'pxb.py')).read()
c="# smaller runs of shapes and lines:";assert s.count(c)==1
open('pxb-cut.py','w').write(s.split(c)[0]);subprocess.check_call(["python3","-I","pxb-cut.py",m])
p=f"{r}/united-states-map.html";h=open(p).read()
for a,b in(("places: 2500,","places: 2500, piece: 500,"),("listed = 1 ? null","listed = 0 ? null")):
    assert h.count(a)==1,(h.count(a),a);h=h.replace(a,b)
open(p,'w').write(h);print('blocks on')
