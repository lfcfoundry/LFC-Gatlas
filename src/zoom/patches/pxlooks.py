# pxlooks.py FOLDER VERSION : two more looks in the Look picker, City lights and Landscape (needs map-lights-VERSION.js and us-lights-VERSION.bin beside the other files)
import sys,glob,os
d,V=sys.argv[1:3];HERE=os.path.dirname(os.path.abspath(__file__))
def ed(f,rs):
    s=open(f).read()
    for a,b in rs: assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w').write(s)
u=d+'/united-states-map/'
w="['waterLines', 'Depth', 'Water lines along the coast', 'switch', false],"
ed(u+'map-styles-%s.js'%V,[(w,w+" ['lightLow', 'Light', 'City lights, edge', 'color', '#ff8f33'], ['lightHigh', 'Light', 'City lights, center', 'color', '#ffcc7a'], ['lightStrength', 'Light', 'City lights, strength', 'range', 0, 0, 2, .05],")])
ed(u+'map-looks-%s.js'%V,[
 ("'Inter,system-ui,sans-serif'] }\n};","'Inter,system-ui,sans-serif'] },\n"+open(HERE+'/looks2.txt').read().rstrip().rstrip(',')+"\n};"),
 ("paper: 'Magazine' }","paper: 'Magazine', lights: 'City lights', landscape: 'Landscape' }"),
 ("OFF = { relief: 0,","OFF = { lightStrength: 0, relief: 0,"),
 ("let ground = null,","let lit = null, ground = null,"),
 ("m.style({ ...OFF, ...l.style }); page(l); }","if (n === 'lights' && !lit) { const g = await mapLights(m, { url: HERE + 'us-lights' + V + '.bin' }); if (lit) g.close(); else m.add(lit = g); if (turn !== asked) return; } m.style({ ...OFF, ...l.style, ...lightsFor(n) }); page(l); }"),
 ("window.useLook = async","// the lights stand for people, so they show with people counts by place; every other figure keeps the dark map and takes the colors of Night\nconst lightsFor = n => n !== 'lights' || window.key === 'people' && (window.kindNow || 'places') === 'places' ? {} : { palette: LOOKS2.night.style.palette, lightStrength: 0 };\nwindow.lookFit = (m = window.map) => { if (now !== 'lights' || !lit) return false; const w = { ...LOOKS2.lights.style, ...lightsFor('lights') }, S = m.style(); if (S.lightStrength !== w.lightStrength) m.style({ ...S, palette: w.palette, lightStrength: w.lightStrength }); return w.lightStrength > 0; };\nwindow.useLook = async")])
z='<script src="united-states-map/map-zoom-%s.js"></script>'%V
for n in('united-states-map.html','v.html'):
    f=d+'/'+n
    if not os.path.exists(f): continue
    ed(f,[(z,z+'<script src="united-states-map/map-lights-%s.js"></script>'%V),("hexField.plug, roadPlug]","hexField.plug, roadPlug, lightPlug]"),
     ("n === 'night' ? '#04070d'","n === 'night' || n === 'lights' ? '#04070d'"),
     ("const dress = () => { const g = kind === 'gravity';","const dress = () => { window.kindNow = kind; const lights = window.lookFit && lookFit(m); const g = kind === 'gravity';"),
     ("`${UNIT[key]}${","`${lights ? 'Each light is a neighborhood, brighter where more people live. Land: people per square mile' : UNIT[key]}${")])
print('ok')
