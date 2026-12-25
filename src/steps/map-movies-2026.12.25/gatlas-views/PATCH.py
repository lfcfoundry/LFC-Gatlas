# python3 PATCH.py FOLDER VERSION : second Animate patch, "Map snapshots". Run after ../gatlas/PATCH.py with the same FOLDER and VERSION. Stops if a spot has changed.
import sys, shutil, pathlib
folder, version = pathlib.Path(sys.argv[1]), sys.argv[2]
here = pathlib.Path(__file__).resolve().parent
page, out = folder / 'united-states-map.html', folder / f'united-states-map/movies-{version}'
def one(text, anchor, new):
    n = text.count(anchor)
    if n != 1: sys.exit(f'PATCH STOPPED: expected one "{anchor}", found {n}')
    return text.replace(anchor, new)
panel = out / 'movie-panel.js'
if not panel.exists(): sys.exit('PATCH STOPPED: run the first Animate patch first')
anchor = f"window.animHooks = {{ base: 'united-states-map/movies-{version}/' }}; "
s = one(page.read_text(), anchor, anchor + "window.animHooks.state = () => ({ F, key, kind, UNIT, cols, map: m }); ")
p = one(panel.read_text(), "await load('clip-writer.js'); })();", "await load('clip-writer.js'); await load('movie-views.js'); window.animViews(box); })();")
page.write_text(s); panel.write_text(p)
shutil.copy(here / 'movie-views.js', out / 'movie-views.js')
shutil.copy(here.parent / 'map-movie.js', out / 'map-movie.js')
print('patched', page, 'with map snapshots')
