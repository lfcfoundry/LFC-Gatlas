# pxlayer.py FOLDER : after Gravity and back to Places, a change of look brought Gravity's colors back (the page forgot the layer only in one of its two names)
import sys,os
d=sys.argv[1]
for n in('united-states-map.html','v.html'):
    f=d+'/'+n
    if not os.path.exists(f): continue
    s=open(f).read();a="if (layer) { m.remove(layer); layer = null; }";assert s.count(a)==1;open(f,'w').write(s.replace(a,"if (layer) { m.remove(layer); layer = window.layer = null; }"))
print('ok')
