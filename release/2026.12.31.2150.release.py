# python3 -I release.py BASE_FOLDER OLD NEW OUT_FOLDER : version NEW from published OLD; the Test goes on when something cannot load, and Gravity colors small places from nearby cities only
import sys,os,re,shutil
L,O,N,X=sys.argv[1:5];U='/united-states-map/'
def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]);return t.replace(a,b)
keep=re.compile('in-between-([0-9.]+)')
def new(t):
    k=keep.findall(t);t=keep.sub('\0',t).replace(O,N)
    for q in k:t=t.replace('\0','in-between-'+q,1)
    return t
shutil.rmtree(X,ignore_errors=True);os.makedirs(X+U)
for n in sorted(os.listdir(L+U)):
    if n=='data': shutil.copytree(L+U+n,X+U+n)
    elif O in n:(shutil.copytree if os.path.isdir(L+U+n) else shutil.copyfile)(L+U+n,X+U+n.replace(O,N))
for d,_,fs in os.walk(X+U):
    for f in fs:
        if f.endswith(('.js','.json')):
            q=d+'/'+f;t=open(q,encoding='utf8').read()
            if O in t:open(q,'w',encoding='utf8').write(new(t))
p=X+U+'map-measure-'+N+'.js';t=open(p,encoding='utf8').read()
t=rep(t,"if (await setup() === 'skip') continue;","""/* a part that cannot load, or takes over a minute, is named in the report and the Test goes on */ let ready_ = null; try { ready_ = await Promise.race([setup(), wait(60000).then(() => { throw Error('over a minute'); })]); } catch (e) { console.error(e); (window.notOpen ||= []).push(name); continue; } if (ready_ === 'skip') continue;""")
t=rep(t,"m.timing = null; /* one picture:","m.timing = null; /* asked only while the map rests */ const gerr = g.getError(); /* one picture:")
t=rep(t,"out.push({ name, slow,","out.push({ name, gerr, slow,")
open(p,'w',encoding='utf8').write(t)
p=X+U+'map-layers-'+N+'.js';t=open(p,encoding='utf8').read()
t=rep(t,"const any = (p, x, y) => { const u = unit(p), l = []; let s = 0, nd = 1e9, nj = -1; for (const j of S.byPart[p] || []) {","""/* the cities that can lie within CUT of a place, by squares as wide as CUT, in the order of byPart so that every sum is the same to the last digit. With none there, all cities are asked for the nearest */
  const squares = {}, near = (p, x, y, u) => { const g = squares[p] ||= { side: S.CUT / u * 1.000001, at: new Map() }, a = Math.floor(x / g.side), b = Math.floor(y / g.side), key = a + ' ' + b; let l = g.at.get(key); if (!l) g.at.set(key, l = (S.byPart[p] || []).filter(j => Math.abs(Math.floor(centers[j].x / g.side) - a) < 2 && Math.abs(Math.floor(centers[j].y / g.side) - b) < 2)); return l; };
  const any = (p, x, y, all) => { const u = unit(p), l = []; let s = 0, nd = 1e9, nj = -1; for (const j of all ? S.byPart[p] || [] : near(p, x, y, u)) {""")
t=rep(t,"l.push([j, q]); } } if (!l.length && nj >= 0)","l.push([j, q]); } } if (!l.length && !all) return any(p, x, y, true); if (!l.length && nj >= 0)")
t=rep(t,"const c = color.get(q.id); if (c) return c; const l = any(q.part, q.x, q.y); if (!l.length)","""const c = color.get(q.id); if (c) return c; /* the same sums as any(), without making a list for each place */ { const p = q.part, u = unit(p); let s = 0, n = 0; for (const j of near(p, q.x, q.y, u)) { const dx = q.x - centers[j].x, dy = q.y - centers[j].y, d = Math.sqrt(dx * dx + dy * dy) * u; if (d <= S.CUT) { const e = size[j] * Math.exp(d * fade); s += e; held[n] = e; whose[n++] = j; } } if (n) { let b = 0, top = held[0] / s; for (let i = 1; i < n; i++) { const e = held[i] / s; if (e > top) { top = e; b = i; } } return tint(whose[b], top); } } const l = any(q.part, q.x, q.y); if (!l.length)""")
t=rep(t,"  const squares = {}, near =","  const held = new Float64Array(J), whose = new Int32Array(J), squares = {}, near =")
open(p,'w',encoding='utf8').write(t)
# a finer level opens only when its places have their colors, and those are worked out a few ms at a time. Until then the coarser level stays
p=X+U+'map-zoom-'+N+'.js';t=open(p,encoding='utf8').read()
t=rep(t,"if (c.want) { paints--; paint(c); } else if (paints > 0 && colors(c))","if (c.want && !(own && shut_(l))) { paints--; paint(c); } else if (paints > 0 && (c.want || !due_) && performance.now() - tp < most_ && colors(c))")
t=rep(t,"const colors = c => { if (!own) return true;","const shut_ = l => ready && !opening && l.i > first && !l.open, due_ = !!own && L.some(l => shut_(l) && l.cells.some(c => c.want && c.state === 3 && (c.fig !== figKey || c.look !== look))); /* areas that are waited for come first, and get more of a picture while nothing moves */ const still_ = due_ && !act(), most_ = still_ ? 12 : 3, many_ = still_ ? 6e3 : 1500; let paints = still_ ? 8 : 2; const colors = c => { if (!own) return true;")
t=rep(t,"const got = w.filter(c => c.state === 3).length;","const got = w.filter(c => c.state === 3 && !(own && ready && !opening && (c.fig !== figKey || c.look !== look))).length;")
t=rep(t,"else if (l.open && !got) l.open = false;","else if (l.open && !w.some(c => c.state === 3)) l.open = false;")
t=rep(t,"let paints = 2, ahead_ = 0;","let ahead_ = 0;")
t=rep(t,"performance.now() - tp < 3 && ahead_ < 1500;","performance.now() - tp < most_ && ahead_ < many_;")
t=rep(t,"spareTime && !line0.length) { stale_:","spareTime && !line0.length && !due_) { stale_:")
t=rep(t,"q.cells.every(c => c.state === 3 && c.color ||","q.cells.every(c => c.state === 3 && c.color && !(own && (c.fig !== figKey || c.look !== look)) ||")
open(p,'w',encoding='utf8').write(t)
t=new(open(L+'/united-states-map.html',encoding='utf8').read())
t=rep(t,"(window.notOpen ||= []).push(id); console.error(e);","(window.notOpen ||= []).push('the look ' + id); console.error(e);")
t=rep(t,"NOT MEASURED, the look did not open: ' + notOpen.join(', ')","NOT MEASURED, could not load: ' + notOpen.join('; ')")
t=rep(t,"b.textContent = 'Starting'; window.testing","b.textContent = 'Starting'; window.notOpen = null; window.testing")
t=rep(t,".finally(() => { window.testing = null; }); b.disabled = false; b.textContent = 'Test';",".catch(e => { window.err = String(e && e.stack || e); return null; }).finally(() => { window.testing = null; }); b.disabled = false; b.textContent = 'Test'; if (!v || !v.out.length) { window.testBefore = null; return window.note_('The Test could not finish. Please reload the page and try again.'); }")
t=rep(t,"so the Test ended there.</p>` : ''}<div class=\"all\">","so the Test ended there.</p>` : ''}${window.notOpen ? `<p>Not measured, because it could not load: ${notOpen.join('; ')}. Reload the page and run the Test again.</p>` : ''}<div class=\"all\">")
t=rep(t,"graphics error ${m.gl.getError()}","graphics error ${[...v.out.filter(o => o.gerr).map(o => o.gerr + ' during or just before ' + o.name), m.gl.getError()].filter((e, i, a) => e || a.length < 2).join('; ')}")
open(X+'/united-states-map.html','w',encoding='utf8').write(t);print('made',N)
