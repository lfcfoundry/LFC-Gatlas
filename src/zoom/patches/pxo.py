# zooming out, the coarser picture that is drawn ahead (counties) fades in over the finer one (tracts) as its scale comes near, so the switch itself shows nothing new: python3 pxo.py web/us/map-zoom.js (last)
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("  const showSheets = dt => {","""  let near_ = null, nearA = 0; const nearer = (dt, raw_) => { // the next picture out, if it is ready and fills the screen
    if (o.melt === false || behind > .12 || bare || fly || !act_() || speed[2] > -2e-4 || !raw_ && !(shownSheet && shownSheet.b)) { near_ = null; nearA = 0; return; }
    const f = raw_ ? topW : finest(shownSheet), v = view(); let q = null; for (const p of sheets) if (p.b && p !== shownSheet && p.era === era && p.k < (raw_ ? k : shownSheet.k) * .98 && k / p.k < 2.6 && (!job || job.p !== p) && holds(p.b, rectOf(v, p.k, p.a), 2) && finest(p) < f && (!q || p.k > q.k)) q = p;
    if (!q) { nearA = Math.max(0, nearA - dt / 80); if (!nearA) near_ = null; q = near_; if (!q || !q.b || !sheets.includes(q) || !holds(q.b, rectOf(v, q.k, q.a), 2)) { near_ = null; nearA = 0; return; } }
    else { if (near_ !== q && nearA && near_ && finest(near_) !== finest(q)) nearA = 0; near_ = q; const want = clamp((2.3 - k / q.k) / 1.1, 0, 1); nearA = Math.min(Math.max(nearA, want), nearA + Math.min(dt, 34) / 90); }
    if (nearA > 0) { showSheet(q, ease(nearA)); m.eased = (m.eased || 0) + 1; } };
  const showSheets = dt => { const more = showSheets_(dt); nearer(dt); return more; }, showSheets_ = dt => {""")
# the melt starts from what was on show: the part of the new picture that was already there is not taken away again
r("finest(shownSheet) !== finest(b)) { keepOld(","finest(shownSheet) !== finest(b) && !(near_ && finest(near_) === finest(b) && nearA > .85)) { const had = near_ && finest(near_) === finest(b) ? ease(nearA) : 0; keepOld(")
r("begin(); } fading =","begin(); if (melting && had) melting.a = Math.min(melting.a, 1 - had); near_ = null; nearA = 0; } fading =")
r("for (const w of list) { work_.real += w[0]; w[1](); } }","for (const w of list) { work_.real += w[0]; w[1](); } aim(view()); nearer(dt, true); }")
# the kept picture's place in memory, made when first needed
i=s.index("let q = old[i]; if (!q || q.w !== W0"); j=s.index("\n",i); body=s[i:j]; s=s[:i]+"const q = room_(i);"+s[j:]
r("let melting = null; const keepOld","let melting = null; const room_ = i => { const W0 = cv.width, H0 = cv.height; "+body+" return q; };\n  const keepOld")
# with nothing ready, the finer places are drawn once more at the moment they are given up, a little wider than the screen, and melt away over the coarser ones
r("  const showOld = g => {","""  const giveUp = l => { if (o.melt === false || behind > .12 || bare || fly || opening || !ready || !act_() || speed[2] > -2e-4) return; const kk = k / 1.4, v = Object.assign(V(kk, cx, cy, T), { w: W / 2 / kk, h: Hh / 2 / kk }), list = L.flatMap(q => q.plain || q.i <= first || q.i <= l.i && (q === l || q.open) ? q.cells.filter(c => c.state === 3 && c.P !== lifted && inView(c.b, v)) : []); if (!list.some(c => c.level === l.i)) return;
    const q = room_(melting ? 1 - melting.i : 0); gl.bindFramebuffer(gl.FRAMEBUFFER, q.f); gl.viewport(0, 0, cv.width, cv.height); aim(v); begin(); soften = true; const work = scene(v, true, list); soften = false; for (const w of work) w[1](); melting = { i: old.indexOf(q), v, a: 1, hold: 0, out: 1, full: [-.2, -.2, 1.2, 1.2] }; gl.bindFramebuffer(gl.FRAMEBUFFER, null); aim(view()); m.givenUp = (m.givenUp || 0) + 1; };
  const showOld = g => {""")
r("if (!w.length) { l.open = false; continue; }","if (l.open) { const on = l.cells.some(c => c.state === 3 && (!c.b || seen(c.b)) && opens(l, c, k)); if (on) l.gone = 0; else if (!l.gone) { l.gone = 1; if (act && ready) giveUp(l); } } if (!w.length) { l.open = false; continue; }")
r("ease(g.a) * clamp((z - .72) * 5, 0, 1)","ease(g.a) * clamp((z - (g.out ? 1 : .72)) * 5, 0, 1)")
r("(speed[2] < -2e-4 ? 110 : 260)","(g.out ? 220 : speed[2] < -2e-4 ? 110 : 260)")
r("k / g.v.k < .73","k / g.v.k < (g.out ? 1.001 : .73)")
r("!(melting && melting.hold > 0) && shownSheet.era","!(melting && (melting.hold > 0 || melting.out)) && shownSheet.era")
# once finer places are on show, an older ready picture without them is never brought back: it flashed the counties for a picture or two in the middle of a zoom in
r("  const blown = () => {","  let shownAt = -1; const back_ = p => { if (bare || shownAt <= first || !p || !p.b) return false; if (topAt[0] !== last) { topAt[0] = last; topAt[1] = first; for (const l of L) if (!l.plain && l.i > topAt[1] && l.open && l.cells.some(c => c.state === 3 && (!c.b || seen(c.b)) && opens(l, c, k))) topAt[1] = l.i; } const top = Math.min(shownAt, topAt[1]); if (top <= first) return false; return finest(p) < top; }, topAt = [-1, 0];\n  const blown = () => {")
r("s = c + (p.era === era ? 0 : 20) +","s = c + (p.era === era ? 0 : 20) + (act_() && back_(p) ? 30 : 0) +")
r("return !!p && p.era === era && z <= loose()","return !!p && p.era === era && !(act_() && back_(p)) && z <= loose()")
r("aim(view()); nearer(dt, true); }","aim(view()); nearer(dt, true); shownAt = topAt[0] === last ? topAt[1] : topW; }")
r("nearer(dt); return more; }","nearer(dt); shownAt = shownSheet && shownSheet.b ? finest(shownSheet) : -1; return more; }")
open(dst,'w').write(s); print('pxo')
