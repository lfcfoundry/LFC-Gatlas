# python3 PATCH.py FOLDER VERSION : adds the "Animate" button to a built LFC-Gatlas folder that already has "Your data". Stops if a spot has changed.
import sys, shutil, pathlib, re
folder, version = pathlib.Path(sys.argv[1]), sys.argv[2]
here = pathlib.Path(__file__).resolve().parent
page = folder / 'united-states-map.html'
s = page.read_text()
def stop(why): sys.exit('PATCH STOPPED: ' + why)
def one(text, anchor, new):
    n = text.count(anchor)
    if n != 1: stop(f'expected one "{anchor}", found {n}')
    return text.replace(anchor, new)
m = re.search(r"window\.ownHooks = \{ base: '(united-states-map/own-data-[\d.]+/)'", s)
if not m: stop('the "Your data" patch is not in this page')
own = folder / m.group(1)
base = f'united-states-map/movies-{version}/'
hook = ("window.animHooks = { base: '" + base + "' }; "
  "{ const b = document.createElement('button'); b.type = 'button'; b.id = 'animbtn'; b.dataset.k = 'anim'; b.textContent = 'Animate'; setTimeout(() => document.getElementById('ownbtn').after(b), 0); "
  "b.onclick = async () => { b.disabled = true; try { if (!window.animOpen) await new Promise((ok, no) => { const c = document.createElement('script'); c.src = '" + base + "movie-panel.js'; c.onload = ok; c.onerror = () => no(Error('load')); document.head.append(c); }); await window.animOpen(); b.textContent = 'Animate'; } catch (e) { b.textContent = 'Animate did not load. Tap to try again.'; console.error(e); } b.disabled = false; }; } ")
anchor = "if (location.hash.includes('own=')) setTimeout(go, 0); } "
s = one(s, anchor, anchor + hook)
# the panel tells Animate which figures it is showing
panel = own / 'own-data-panel.js'
p = panel.read_text()
if 'window.ownSeries=' not in p:   # newer "Your data" panels publish this themselves
    p = one(p, 'const paint=()=>{const i=+when.value', "window.ownSeries={layer:p.layer,name,kind:v.kind,times:v.times,outs:v.outs,breaks:b,colors:ramp,labels,when:()=>+when.value};const paint=()=>{const i=+when.value")
for f in ['us-counties.lfcg', 'us-states.lfcg']:
    if not (own / f).exists(): stop(f'{f} is missing from the Your data folder')
out = folder / base
out.mkdir(parents=True, exist_ok=True)
for f in [here / 'movie-panel.js', here.parent / 'map-movie.js', here / 'gif-writer.js', here / 'clip-writer.js']:
    shutil.copy(f, out / f.name)
panel.write_text(p)
page.write_text(s)
print('patched', page, 'and added', base)
