# pxmore.py FOLDER VERSION : five more looks in the Look picker: newspaper gray, two street maps, Atlas land (Swiss-style mountains), faded by people. After pxlooks.py. Working names.
import sys,os
d,V=sys.argv[1:3];HERE=os.path.dirname(os.path.abspath(__file__))
def ed(f,rs):
    s=open(f).read()
    for a,b in rs: assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w').write(s)
u=d+'/united-states-map/'
ed(u+'map-styles-%s.js'%V,[(" ['lightLow', 'Light',"," ['fade', 'Color', 'Turn pale where few people live', 'range', 0, 0, 1, .05], ['lightLow', 'Light',")])
# places with few people turn toward the color of empty land. Not for people themselves: that figure already says it
ed(u+'map-zoom-%s.js'%V,[("if (h) q = typeof h === 'string' ? hex(h) : h; } if (c.keep && !c.keep[i]) q = out;","if (h) q = typeof h === 'string' ? hex(h) : h; } else if (S.fade > 0 && !fig.crowd && q !== ND && !bare) { const a = d.cols.people, b = d.cols.land, e = a && b && b[i] > 0 ? Math.min(1, Math.max(.07, Math.log10(Math.max(a[i], .01) / b[i] / 8) / 2.1)) : 1, f = 1 - (1 - e) * S.fade; if (f < 1) q = [LD[0] + (q[0] - LD[0]) * f, LD[1] + (q[1] - LD[1]) * f, LD[2] + (q[2] - LD[2]) * f, 1]; } if (c.keep && !c.keep[i]) q = out;")])
ed(u+'map-roads-%s.js'%V,[("const style = () => (G.ROAD_LOOKS[look] || G.ROAD_LOOKS.color)[dark() ? 'dark' : 'light'];","let own = null; const style = () => look === 'color' && own || (G.ROAD_LOOKS[look] || G.ROAD_LOOKS.color)[dark() ? 'dark' : 'light'];"),
 ("sig = on.join() + look + dark()","sig = on.join() + look + (own ? own.inner[0] : '') + dark()"),
 ("look(n) { look = n; T.again(); },","look(n) { look = n; T.again(); }, /* highway colors that belong to a map look; they show under Color */ tint(c) { if (c === own) return; own = c || null; T.again(); },")])
ed(u+'map-looks-%s.js'%V,[
 ("nameWeight:700,ink:'#10231d'},ui:['#f7faf3','#12312a','Inter,system-ui,sans-serif']}\n};","nameWeight:700,ink:'#10231d'},ui:['#f7faf3','#12312a','Inter,system-ui,sans-serif']},\n"+open(HERE+'/looks3.txt').read().rstrip()+"\n};"),
 ("atlas: 'Atlas'","atlas: 'Atlas border'"),
 ("landscape: 'Landscape' }","landscape: 'Landscape', gray: 'Newspaper gray', street: 'Street map', today: 'Street map, new', swiss: 'Atlas land', fade: 'Faded by people' }"),
 ("OFF = { lightStrength: 0,","OFF = { fade: 0, lightStrength: 0,"),
 ("window.useLook = async (n, m = window.map) => {","// a street map comes with its highways on. They go off again with the look, unless the reader changed them\nlet roadsMine = ''; const roadsFor = n => { const R = window.roads, l = LOOKS2[n] && LOOKS2[n].roads; if (!R || !R.tint) return; R.tint(l || null); const want = l && !l.off, on = R.on.join(); if (roadsMine && on === roadsMine && !want) { R.set([false, false, false]); roadsMine = ''; } else if (want && !R.on.some(x => x)) { R.set([true, true, false]); roadsMine = R.on.join(); } else if (on !== roadsMine) roadsMine = ''; };\nwindow.useLook = async (n, m = window.map) => {"),
 ("m.figure(window.key || 'people'); window.roadUi","roadsFor(n); m.figure(window.key || 'people'); window.roadUi")])
for n in('united-states-map.html','v.html'):
    f=d+'/'+n
    if not os.path.exists(f): continue
    ed(f,[("title: 'Where America lives',","title: 'Where America lives', crowd: 1,"),
     ("${F[key].survey ? ', 2020 to 2024 survey estimate' : ''}","${F[key].survey ? ', 2020 to 2024 survey estimate' : ''}${window.lookNow === 'fade' && !(kind === 'hex') ? F[key].crowd ? '. Pick Income or another figure to see it faded by people' : '. Pale: few people live there' : ''}")])
print('ok')
