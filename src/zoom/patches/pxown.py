# python3 PATCH.py FOLDER VERSION : adds the "Your data" panel to a built LFC-Gatlas folder. Stops if a spot has changed.
import sys, shutil, pathlib
folder, version = pathlib.Path(sys.argv[1]), sys.argv[2]
here = pathlib.Path(__file__).resolve().parent.parent
page = folder / 'united-states-map.html'
s = page.read_text()
def once(anchor, new):
    global s
    n = s.count(anchor)
    if n != 1: sys.exit(f'PATCH STOPPED: expected one "{anchor}", found {n}')
    s = s.replace(anchor, new)
base = f'united-states-map/own-data-{version}/'
hooks = ("window.ownHooks = { base: '" + base + "', before: null, "
  "show(fig, least) { this.before ||= key; F.own = fig; UNIT.own = 'Your own figures'; setKind('places').then(() => { key = 'own'; m.figure('own'); m.least(least); dress(); }); }, "
  "marks() { const mine = key === 'own' && kind === 'places', note = document.getElementById('note'), btn = document.getElementById('ownbtn'); note.style.display = mine ? 'none' : ''; if (btn) { btn.disabled = false; btn.setAttribute('aria-pressed', mine); } if (!mine) return; m.least(F.own.floor); document.getElementById('what').textContent = F.own.floor ? 'Your own table, by county. The map stops at counties, so a county figure never stands for a smaller place.' : 'Your own table, by state. The map stops at states, so a state figure never stands for a smaller place.'; document.getElementById('src').textContent = 'Shapes: US Census Bureau. Figures: your own table'; }, "
  "back() { if (key !== 'own') return; key = this.before || 'people'; this.before = null; m.figure(key); m.least(window.GS && m.groups() ? 'county' : null); dress(); } }; "
  "{ const b = document.createElement('button'); b.type = 'button'; b.id = 'ownbtn'; b.dataset.k = 'own'; b.textContent = 'Your data'; setTimeout(() => document.getElementById('figs').prepend(b), 0); const go = async () => { b.disabled = true; try { if (!window.ownOpen) await new Promise((ok, no) => { const c = document.createElement('script'); c.src = '" + base + "gatlas-data.js'; c.onload = ok; c.onerror = () => no(Error('load')); document.head.append(c); }); await window.ownOpen(); b.textContent = 'Your data'; } catch (e) { b.textContent = 'Your data did not load. Tap to try again.'; console.error(e); } b.disabled = false; }; b.onclick = go; if (location.hash.includes('own=')) setTimeout(go, 0); } ")
once('const dress = () => {', hooks + 'const dress = () => { setTimeout(() => window.ownHooks.marks(), 0); ')
once("'No figure published here'", "(f.own ? 'Your table has no figure here' : 'No figure published here')")
out = folder / base
out.mkdir(parents=True, exist_ok=True)
for f in sorted((here.parent / 'own-data').iterdir()):
    shutil.copy(f, out / f.name)
page.write_text(s)
print('patched', page, 'and added', base)
