# pto.py united-states-map.html VERSION: the opening. Everything the first picture needs is asked for at once; the long list of cities is read after that picture stands
import sys
f,V=sys.argv[1:3]; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
D='united-states-map/'
i=s.index('<script src=')
s=s[:i]+f"""<script>/* asked for at once, while the page's own code is still arriving */ if (location.protocol !== 'file:') {{ const get = u => fetch('{D}' + u).then(r => {{ if (!r.ok) throw Error(u); return r; }}), off = p => (p.catch(() => {{}}), p); window.EARLY = {{ wasm: off(get('geo2-{V}.wasm').then(r => r.arrayBuffer()).then(b => WebAssembly.compile(b))), reader: off(get('geo2-{V}.js').then(r => r.text())), earcut: off(get('earcut-{V}.min.js').then(r => r.text())), opening: off(get('us-opening-{V}.bin').then(r => r.arrayBuffer())), few: off(get('us-first-cities-{V}.json').then(r => r.json())) }}; }}</script>
"""+s[i:]
r(f"wasm = await WebAssembly.compile(await body('{D}geo2-{V}.wasm'));",f"E = window.EARLY || {{}}, wasm = await (E.wasm || body('{D}geo2-{V}.wasm').then(b => WebAssembly.compile(b)));")
a=s.index("  const C = await (await Geo.openPoints("); b=s.index("  const phone = innerWidth < 641")
o=s[a:b]
j=o.index(", cities = Array.from("); k=o.index("\n",j); listx=o[j+len(", cities = "):k].rstrip(';')
m0=o.index("  const alone_ = new Map(); {"); sp=o[m0+len("  const alone_ = new Map(); "):].rstrip('\n')
s=s[:a]+"  const alone_ = new Map(), everyCity = async () => { "+o[len("  "):j]+", cities = "+listx+";\n"+o[k+1:m0]+"  "+sp+" return cities; };\n  // the first picture needs only the biggest cities; the long list follows when it stands\n  const few = await (E.few || Promise.reject()).catch(() => null); let cities = few ? few.map(([n, x, y, p, d]) => { const c = [n, x, y, p, 0]; if (d) alone_.set(c, d); return c; }) : await everyCity();\n"+s[b:]
r(f"earcut: await text('{D}earcut-{V}.min.js')",f"earcut: await (E.earcut || text('{D}earcut-{V}.min.js'))")
r(f"reader: await text('{D}geo2-{V}.js'), wasm,",f"reader: await (E.reader || text('{D}geo2-{V}.js')), wasm, opening: E.opening,")
r("  await m.settle(); window.done = true; { const h = $('#hello'); h.className = 'off'; setTimeout(() => h.remove(), 600); }","  { const h = $('#hello'); h.className = 'off'; setTimeout(() => h.remove(), 600); } if (few) { await new Promise(r => requestAnimationFrame(() => setTimeout(r, 0))); const all = await everyCity(); await m.places(all); cities = all; } await m.settle(); window.done = true;")
open(f,'w').write(s)
