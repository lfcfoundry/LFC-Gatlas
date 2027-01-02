# python3 -I release.py BASE_FOLDER OLD NEW OUT_FOLDER : the small-jerks fix behind a switch, and ?compare runs zooms with and without it in turns
import sys,os,re,shutil
L,O,N,X=sys.argv[1:5];U='/united-states-map/'
def rep(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]);return t.replace(a,b)
keep=re.compile('in-between-([0-9.]+)')
def new(t):
    k=keep.findall(t);t=keep.sub('\0',t).replace(O,N)
    for q in k:t=t.replace('\0','in-between-'+q,1)
    return t
shutil.rmtree(X,ignore_errors=True);os.makedirs(X+U)
for n in sorted(os.listdir(L+U)):
    if n in ('data','modules'): shutil.copytree(L+U+n,X+U+n)
    elif O in n:(shutil.copytree if os.path.isdir(L+U+n) else shutil.copyfile)(L+U+n,X+U+n.replace(O,N))
for d,_,fs in os.walk(X+U):
    for f in fs:
        if f.endswith(('.js','.json')) and '/modules' not in d:
            q=d+'/'+f;t=open(q,encoding='utf8').read()
            if O in t:open(q,'w',encoding='utf8').write(new(t))
p=X+U+'map-zoom-'+N+'.js';t=open(p,encoding='utf8').read()
# the fix, behind m.spread, which is off unless the comparison turns it on
t=rep(t,"even: o.even ?? 1,","spread: 0, even: o.even ?? 1,")
t=rep(t,"if (++n > 1) return null; }","if (++n > (m.spread && tight !== 2 && most() > 5 ? 2 : 1)) return null; } /* spread: up to three pictures ahead while there is time to spare. The wide ones hold the most shapes, and made at the last moment they can make a zoom jerk */")
t=rep(t,"return clamp(rest / Math.max(1, (due - t_) / pace_ - 2), 3e4, m.cap || 1e6); };","const left_ = (due - t_) / pace_, need_ = rest / Math.max(1, left_ - 2); if (!m.spread) return clamp(need_, 3e4, m.cap || 1e6); /* quiet pictures do as much as the graphics side has shown it can, so less is left for crowded ones. After a late picture the next takes little, if the due time allows */ return tight === 2 && left_ > 6 && need_ < zcap * 1.5 ? Math.max(8e3, need_ * .5) : clamp(Math.max(need_, zcap), 2e4, m.cap || 1e6); };")
t=rep(t,"let zslice = 8e4;","let zslice = 8e4, zcap = 4e4;")
t=rep(t,"const governor = gap => { ","const governor = gap => { if (m.spread && zoomed) { if (tight === 2) zcap = Math.max(2e4, zcap * .75); else if (!tight && gap < 20) zcap = Math.min(1.2e5, zcap * 1.04); } ")
t=rep(t,"const q = { a: t0, f:","const q = { s: shownSheet && shownSheet.k ? k / shownSheet.k : 1, a: t0, f:")
open(p,'w',encoding='utf8').write(t)
p=X+U+'map-measure-'+N+'.js';t=open(p,encoding='utf8').read()
t=rep(t,"seen: window.screenBeats(took),","stretch: Math.max(1, ...took.map(q => q.s || 1)), seen: window.screenBeats(took),")
open(p,'w',encoding='utf8').write(t)
t=new(open(L+'/united-states-map.html',encoding='utf8').read())
t=rep(t,"  window.runTest = async tell =>","""  // united-states-map.html?compare : the Test button runs three zooms with today's way of preparing pictures and with a new one, four times each, in turns
  const COMPARE = /[?&]compare\\b/.test(location.search); if (COMPARE) $('#test').textContent = 'Compare';
  const compared = v => { const W = ["today's way", 'new way'], K = [...new Set(v.out.filter(o => !o.name.endsWith('warm-up')).map(o => o.name.split(', ')[0]))], of = (k, w) => v.out.filter(o => (!k || o.name.startsWith(k + ',')) && o.name.endsWith(W[w])), sum = (k, w) => of(k, w).reduce((n, o) => n + o.seen.hitches, 0), top = (k, w) => of(k, w).length ? Math.round(Math.max(...of(k, w).map(o => o.seen.longest))) + ' ms' : 'not run', secs = w => Math.round(of('', w).reduce((n, o) => n + o.seconds, 0)), bare = w => Math.round(100 * Math.max(0, ...(v.bare || []).filter(q => q[0].endsWith(W[w])).map(q => q[1]))), big = w => Math.max(...of('', w).map(o => o.stretch)).toFixed(2); return { html: `<b>Two ways to prepare the next picture, in turns</b><div class="met">Today's way: ${sum('', 0)} hitches<br>New way: ${sum('', 1)} hitches</div><p>${secs(0) === secs(1) ? `In ${secs(0)} seconds of zooming each.` : `Not finished: ${secs(0)} seconds of today's way, ${secs(1)} of the new way, so the two cannot be compared.`} A hitch is a wait over 21 ms between two pictures.</p><div class="all"><table><tr><th>Hitches</th><th>Today's way</th><th>New way</th></tr>${K.map(k => `<tr><td>${k}</td><td>${sum(k, 0)}</td><td>${sum(k, 1)}</td></tr>`).join('')}<tr><th>Longest wait</th><th></th><th></th></tr>${K.map(k => `<tr><td>${k}</td><td>${top(k, 0)}</td><td>${top(k, 1)}</td></tr>`).join('')}</table></div>`, text: `COMPARISON. Hitches: today's way ${sum('', 0)} in ${secs(0)} seconds, new way ${sum('', 1)} in ${secs(1)} seconds. Empty spots: today's way ${bare(0)}%, new way ${bare(1)}%. Pictures enlarged at most ${big(0)} times today's way, ${big(1)} the new way\\n` + K.map(k => `${k}: today's way ${of(k, 0).map(o => o.seen.hitches).join(' ')} (longest ${of(k, 0).map(o => Math.round(o.seen.longest)).join(' ')} ms), new way ${of(k, 1).map(o => o.seen.hitches).join(' ')} (longest ${of(k, 1).map(o => Math.round(o.seen.longest)).join(' ')} ms)`).join('\\n') + '\\nBOTH WAYS TOGETHER, all below:\\n' }; };
  window.runTest = async tell =>""")
t=rep(t,"for (let i = 0; i < 200 && m.prepared.left; i++) await new Promise(r => setTimeout(r, 50)); const v = await measureMap(m, moves, tell);","""if (COMPARE) { /* the three take turns, so neither way finds pictures left over from the other */ let turn_ = 0; const three = ['Gravity', 'City lights', 'Styles'].map(n => moves.find(q => q.name === n + ', zoom in and out')), way = (q, w) => ({ ...q, name: q.name.split(',')[0] + [", today's way", ', new way', ', warm-up'][w], setup: async () => { const mine = ++turn_; m.spread = 0; const r = await q.setup(); if (mine === turn_) m.spread = w & 1; return r; } }); moves.length = 0; for (const q of three) moves.push(way(q, 2)); /* the first look at each is slower, so it does not count */ for (let r = 0; r < 4; r++) for (const w of r % 2 ? [1, 0] : [0, 1]) for (const q of three) moves.push(way(q, w)); window.testCount = moves.length; }
    for (let i = 0; i < 200 && m.prepared.left; i++) await new Promise(r => setTimeout(r, 50)); const v = await measureMap(m, moves, tell);""")
t=rep(t,"const again = [","const again = COMPARE ? moves.slice(3, 9) : [")
t=rep(t,"if (!v.out.lost && v.out.some(q => q.name.startsWith('Styles')","m.spread = 0; if (!COMPARE && !v.out.lost && v.out.some(q => q.name.startsWith('Styles')")
t=rep(t,"window.testing = null; kept.over = true;","window.testing = null; m.spread = 0; kept.over = true;")
t=rep(t,"b.disabled = false; b.textContent = 'Test';","b.disabled = false; b.textContent = COMPARE ? 'Compare' : 'Test';")
t=rep(t,"threads, panels ${tucked ? 'hidden' : 'open'}\\n${navigator.userAgent}\\n","threads, panels ${tucked ? 'hidden' : 'open'}\\n${navigator.userAgent}\\n${COMPARE ? compared(v).text : ''}")
t=rep(t,"</div><div class=\"do\"><button>Copy results</button><button>Close</button></div>`;","</div><div class=\"do\"><button>Copy results</button><button>Close</button></div>`; if (COMPARE) R.innerHTML = compared(v).html.replace('<div class=\"all\">', [...R.querySelectorAll(':scope > p')].slice(2).map(p => p.outerHTML).join('') + '<div class=\"all\">') + '<div class=\"do\"><button>Copy results</button><button>Close</button></div>';")
t=rep(t,"window.testing = { text: t, getting: 1, name: n };","window.testing = { text: t, getting: 1, name: COMPARE ? n.split(', ')[0] : n };")
t=rep(t,"/ only, drag$/.test(o.name)","/ only, drag$|, warm-up$/.test(o.name)")
open(X+'/united-states-map.html','w',encoding='utf8').write(t);print('made',N)
