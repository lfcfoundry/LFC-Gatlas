# python3 -I release.py BASE_FOLDER MODULES_FOLDER OLD NEW OUT_FOLDER : map NEW from published OLD. City lights turn into street lamps up close; the Test keeps the screen on
import sys,os,re,shutil,hashlib
L,MD,O,N,X=sys.argv[1:6];U='/united-states-map/';HERE=os.path.dirname(os.path.abspath(__file__))
def rep(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:80]);return t.replace(a,b)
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
# the new drawing of the lights, and City lights 1.0.1 that uses it
b=open(HERE+'/lights.js','rb').read();lights='lights-'+hashlib.sha256(b).hexdigest()[:8]+'.js'
os.makedirs(X+U+'modules/shared');open(X+U+'modules/shared/'+lights,'wb').write(b)
t=open(MD+'/city-lights-1.0.0/module.js',encoding='utf8').read();os.makedirs(X+U+'modules/city-lights-1.0.1')
open(X+U+'modules/city-lights-1.0.1/module.js','w',encoding='utf8').write(rep(t,"version: '1.0.0'","version: '1.0.1'"))
t=new(open(L+'/united-states-map.html',encoding='utf8').read())
t=rep(t,'lights-7d28f669.js',lights);t=rep(t,'"name":"City lights","version":"1.0.0"','"name":"City lights","version":"1.0.1"');t=rep(t,'modules/city-lights-1.0.0/','modules/city-lights-1.0.1/')
# the Test's two extra parts wear what their names say: GS.set for all three groups at once changes only the first
t=rep(t,"for (const i of [0, 1, 2]) GS.set(i, off);","GS.use('Hatched rural'); for (const i of [0, 1, 2]) m.theme(i, off); (window.worn_ ||= {})[n] = m.groups().themes.map(q => q.pattern + '/' + q.border).join(',');")
t=rep(t,"part('borders', { pattern: 'none', border: 'dashed' })","part('borders', { pattern: 'none' })")
# the Test asks for the screen to stay on, and its report names the parts in which the page went out of sight
t=rep(t,"const v = await runTest((n, go) =>","""const away = new Set(), kept = { on: false, lost: false, over: false }; let lock = null; /* Chromium can say what a long frame was spent on */ const held = []; let eye = null; try { if (PerformanceObserver.supportedEntryTypes.includes('long-animation-frame')) { eye = new PerformanceObserver(l => { for (const e of l.getEntries()) if (window.testing && !testing.getting && held.length < 3000) held.push({ part: testing.name || '', ms: e.duration, stuck: e.blockingDuration, before: e.renderStart ? e.renderStart - e.startTime : e.duration, draw: e.renderStart ? (e.styleAndLayoutStart || e.renderStart) - e.renderStart : 0, end: e.styleAndLayoutStart ? e.startTime + e.duration - e.styleAndLayoutStart : 0, ran: e.scripts.map(s => [Math.round(s.duration), (s.invoker || s.invokerType || '?').slice(0, 60), (s.sourceFunctionName || '').slice(0, 30), (s.sourceURL || '').split('/').pop().slice(0, 40), Math.round(s.forcedStyleAndLayoutDuration || 0)]).sort((a, b) => b[0] - a[0]).slice(0, 3) }); }); eye.observe({ type: 'long-animation-frame' }); } } catch { eye = null; } const gone_ = () => { if (window.testing && testing.name) away.add(testing.name); }, stay = async () => { try { lock = await navigator.wakeLock.request('screen'); if (kept.over) return lock.release(); kept.on = true; lock.addEventListener('release', () => { if (kept.over) return; kept.lost = true; if (!document.hidden) setTimeout(() => kept.over || stay(), 1000); }); } catch { /* an older browser, or a battery saver: the report says so */ } }, seen_ = () => { if (document.hidden) gone_(); else stay(); }, off_ = gone_; document.addEventListener('visibilitychange', seen_); addEventListener('blur', off_); stay();
    const v = await runTest((n, go) =>""")
t=rep(t,".finally(() => { window.testing = null; }); b.disabled = false; b.textContent = 'Test';",".finally(() => { window.testing = null; kept.over = true; document.removeEventListener('visibilitychange', seen_); removeEventListener('blur', off_); if (lock) lock.release().catch(() => {}); if (eye) eye.disconnect(); }); const gone = [...away].join(', '); b.disabled = false; b.textContent = 'Test';")
t=rep(t,"`\\nPictures the graphics chip finished late:","`\\nScreen kept on: ${kept.on ? kept.lost ? 'not all the time' : 'yes' : 'no, the browser did not allow it'}. Window or screen went away: ${gone ? 'during ' + gone : 'not seen'}`+ (eye ? '\\nWHAT HELD THE PAGE, from the browser itself: ' + held.length + ' long frames' + held.sort((a, b) => b.ms - a.ms).slice(0, 24).map(q => `\\n   ${Math.round(q.ms)} ms in ${q.part}: ${Math.round(q.before)} before drawing, ${Math.round(q.draw)} in the drawing code, ${Math.round(q.end)} after it; ran ${q.ran.map(s => `${s[1]} ${s[2]} ${s[3]} ${s[0]} ms${s[4] ? ' (layout ' + s[4] + ')' : ''}`).join(' | ') || 'no script'}`).join('') : '') + `\\nPictures the graphics chip finished late:")
t=rep(t,"Reload the page and run the Test again.</p>` : ''}<div class=\"all\">","Reload the page and run the Test again.</p>` : ''}${gone ? `<p>The window or the screen went away during: ${gone}. Those parts can look slower than they are.</p>` : ''}<div class=\"all\">")
open(X+'/united-states-map.html','w',encoding='utf8').write(t);print('made',N,lights)
