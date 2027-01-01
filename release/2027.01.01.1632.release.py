# python3 -I release.py BASE_FOLDER OLD NEW OUT_FOLDER : the Test shows hitches and lag separately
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
p=X+U+'map-measure-'+N+'.js';t=open(p,encoding='utf8').read()
t=rep(t,"window.measureMap = async","""/* What the eye can see, from when each picture began (a) and how long until the graphics side was through with it (t).
   Hitch: a picture comes over 21 ms after the one before (one 1/60 second step plus the clock's own 4 ms). Lag: how long pictures take to come out, which can be long and still perfectly even.
   The step is always 1/60 second: the screen's own pace, as measured at the start, reads too slow on a busy device and would hide hitches. The clock looks every 4 ms, so a wait within 4 ms of two steps counts as two steps (33 ms). */
window.screenBeats = took => { const step = 1000 / 60, sort = a => a.slice().sort((x, y) => x - y), done = [], lags = took.map(q => q.t || 1500); took.forEach((q, i) => { const f = q.a + lags[i]; done.push(i ? Math.max(f, done[i - 1]) : f); }); const waits = done.slice(1).map((f, i) => f - done[i]).map(w => Math.abs(w - 2 * step) <= 4 ? 2 * step : w), l = sort(lags), longest = waits.length ? Math.max(...waits) : NaN, lag = l.length ? l[l.length >> 1] : NaN; return { longest, at: waits.indexOf(longest) + 1, hitches: waits.filter(w => w > 21).length, of: waits.length, lag, behind: Math.max(0, Math.ceil(lag / step - .1) - 1), part: l.filter(x => x > step * 1.1).length / Math.max(1, l.length) }; };
window.measureMap = async""")
t=rep(t,"out.push({ name, gerr, slow,","out.push({ name, gerr, seen: window.screenBeats(took), slow,")
open(p,'w',encoding='utf8').write(t)
t=new(open(L+'/united-states-map.html',encoding='utf8').read())
# a move is smooth when no picture comes over 33 ms after the one before and at most 5 of 100 come late. Lag is told beside it and never fails a move
t=rep(t,"const goal = o => o.longest <= 33.5 && o.within >= 95, line = o => `longest picture","const goal = o => o.seen.longest <= 33.5 && o.seen.hitches <= o.seen.of * .05, old_ = o => o.longest <= 33.5 && o.within >= 95, lagged = o => o.seen.behind > 0 || o.seen.part > .2, lag_ = o => o.seen.behind ? `${Math.round(o.seen.lag)} ms` : lagged(o) ? 'at times' : 'none', line = o => `longest wait between pictures ${Math.round(o.seen.longest)} ms, hitches ${o.seen.hitches} of ${o.seen.of}${goal(o) ? '' : ' (misses the goal)'}, lag ${Math.round(o.seen.lag)} ms${o.seen.behind ? ` (${o.seen.behind} picture${o.seen.behind > 1 ? 's' : ''} behind)` : lagged(o) ? ` (behind at times, ${Math.round(o.seen.part * 100)} of 100 pictures)` : ' (none to speak of)'}. Longest picture")
t=rep(t,"of 100 within 17 ms${goal(o) ? '' : ' (misses the goal)'}","of 100 within 17 ms")
t=rep(t,"met = `Goal: no picture over 33 ms, 95 of 100 within 17 ms. Met in ${v.out.filter(goal).length} of ${v.out.length} moves`","met = `HITCHES. Goal: no wait over 33 ms between two pictures, at most 5 of 100 waits over 21 ms. The clock reads to about 4 ms, so 29 to 37 ms is written as 33. Met in ${v.out.filter(goal).length} of ${v.out.length} moves\\nLAG. Pictures came out a step or more behind in ${v.out.filter(lagged).length} of ${v.out.length} moves\\nThe count before 2027 (hitches and lag together): met in ${v.out.filter(old_).length} of ${v.out.length}`")
t=rep(t,"moves met the goal</div><p>The goal: no picture takes over 33 ms, and 95 of 100 are ready within 17 ms.</p>","moves were smooth</div><p>Smooth means no wait over 33 ms between two pictures, and at least 95 of 100 waits close to 17 ms.</p><p>Lag: in ${v.out.filter(lagged).length} of ${v.out.length} moves the pictures came out a step or more behind the move. That can still look smooth.</p>")
t=rep(t,"<td${o.longest > 33.5 ? ' class=\"miss\"' : ''}>${Math.round(o.longest)} ms</td><td${o.within < 95 ? ' class=\"miss\"' : ''}>${Math.floor(o.within)} of 100</td></tr>`, t => `<tr><th>${t}</th><th>Longest</th><th>In 17 ms</th></tr>`","<td${o.seen.longest > 33.5 ? ' class=\"miss\"' : ''}>${Math.round(o.seen.longest)} ms</td><td${o.seen.hitches > o.seen.of * .05 ? ' class=\"miss\"' : ''}>${o.seen.hitches}</td><td>${lag_(o)}</td></tr>`, t => `<tr><th>${t}</th><th>Longest wait</th><th>Hitches</th><th>Lag</th></tr>`")
open(X+'/united-states-map.html','w',encoding='utf8').write(t);print('made',N)
