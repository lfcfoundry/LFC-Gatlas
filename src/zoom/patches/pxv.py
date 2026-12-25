# phones: two-finger zoom works again; when the graphics chip gives up, the map opens itself again where it was, and the Test says so. python3 pxv.py PAGE.html MAP-ZOOM.js MAP-LOOKS.js MEASURE.js
import sys
page,zoom,looks,meas=sys.argv[1:5]
def edit(p,rs):
    s=open(p).read()
    for a,b in rs:
        assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w').write(s)
edit(zoom,[("w = mapAt(...m0); zz = k, nk =","w = mapAt(...m0), zz = k, nk =")])
edit(looks,[("const turn = ++asked; plain ||= m.style();","const turn = ++asked; window.lookNow = n; plain ||= m.style();")])
edit(meas,[
 ("for (const { name, setup, path, ms } of moves) { tell(name);","for (const { name, setup, path, ms } of moves) { if (g.isContextLost()) { out.lost = window.testLost = name; break; } tell(name);"),
 ("while (q < 2 && performance.now() - t < 9000)","while (q < 2 && !g.isContextLost() && performance.now() - t < 9000)"),
 ("q + 1; } } const waited","q + 1; } if (q < 2 && m.loading) { const l = m.loading; window.waitedFor ||= `${name}: ${l.left} of ${l.all} pieces left, not open: ${l.held.join('+') || 'none'}, moving ${+!!(m.did && m.did.map)}, pictures ${m.peek ? m.peek().slice(0, 160) : ''}`; } } const waited"),
 ("if (u >= 1) return done(); requestAnimationFrame(step);","if (u >= 1 || g.isContextLost()) return done(); requestAnimationFrame(step);"),
 ("clearInterval(beat);\n","clearInterval(beat); if (g.isContextLost()) { out.lost = window.testLost = name; break; }\n")])
s=open(page).read()
# the map is let go before each wait: held as if by a hand it never finished its sharp picture on a phone, and every wait ran to its 9 second limit
q="m.at(path(0)); m.nudge(0, 1); m.redraw(); await"; assert s.count(q)==1; s=s.replace(q,"m.at(path(0)); m.nudge(0, 1); m.redraw(); m.rest(); await")
a="  await m.settle(); window.done = true;"
assert s.count(a)==1
s=s.replace(a,r"""  // when the graphics chip gives up (a phone short of memory does that), nothing can be drawn any more: the page opens again by itself, at the same place and with the same map
  const BACK = 'lfc-map-back', back = (() => { try { const b = JSON.parse(sessionStorage.getItem(BACK)); sessionStorage.setItem(BACK, JSON.stringify(b && { times: b.times })); return b; } catch { return null; } })(), hint = t => { const e = document.createElement('div'); e.setAttribute('role', 'status'); e.textContent = t; e.style.cssText = 'position:absolute;z-index:7;left:50%;bottom:104px;transform:translateX(-50%);background:#12363f;color:#fff;border-radius:12px;padding:10px 14px;font-size:14px;max-width:86vw'; document.body.append(e); setTimeout(() => e.remove(), 6000); };
  const again = window.openAgain = () => { const times = [...(back && back.times || []), Date.now()].slice(-4); try { sessionStorage.setItem(BACK, JSON.stringify({ times, v: m.at(), key, kind, look: window.lookNow, group: GS.look })); } catch { return; } if (times.filter(t => Date.now() - t < 12e4).length > 3) return hint('The graphics on this device stopped several times. Please close other tabs and reload.'); location.reload(); };
  $('#map canvas').addEventListener('webglcontextlost', () => { window.graphicsLost = true; if (window.testing || window.testLost) return; document.hidden ? document.addEventListener('visibilitychange', again, { once: true }) : again(); });
"""+a)
b=" m.keep('county'); m.standIn = "
assert s.count(b)==1
s=s.replace(b,""" if (back && back.v) (async () => { const often = back.times.filter(t => Date.now() - t < 12e4).length > 1; if (back.key !== key) $(`#figs [data-k="${back.key}"]`).click(); if (back.look && back.look !== 'plain') await useLook(back.look); if (back.group && back.group !== 'Off' && !often) GS.use(back.group); await setKind(back.kind); m.at(back.v); m.redraw(); hint(often && back.group !== 'Off' ? 'The graphics stopped again, so the styles are off for now.' : 'The graphics stopped for a moment. The map is back.'); })().catch(e => { window.err = String(e.stack); });"""+b)
# the Test keeps what it measured, names the part where the graphics stopped, and opens the map again when its results are closed
def r(x,y):
    global s
    assert s.count(x)==1,(s.count(x),x[:90]); s=s.replace(x,y)
r("if (v.out.some(q => q.name.startsWith('Styles')","if (!v.out.lost && v.out.some(q => q.name.startsWith('Styles')")
r("v.out.push(...w.out); }","v.out.push(...w.out); v.out.lost = w.out.lost; }")
r("getting: 1 }; GS.use(look0); await setKind(was); await home(); return v; };","getting: 1 }; if (v.out.lost) return v; GS.use(look0); await setKind(was); await home(); return v; };")
r(".join('\\n') + `\\nMemory: shapes",".join('\\n') + (v.out.lost ? `\\nTHE GRAPHICS STOPPED during: ${v.out.lost}. The Test ended there.` : '') + `\\nMemory: shapes")
r("<b>How smooth it was on this device</b>","<b>How smooth it was on this device</b>${v.out.lost ? `<p>The graphics on this device stopped during \"${v.out.lost}\", so the Test ended there.</p>` : ''}")
r("x.onclick = () => R.style.display = 'none';","x.onclick = () => { R.style.display = 'none'; if (v.out.lost || window.graphicsLost) openAgain(); };")
# two made-up fingers, spread apart: says whether zooming by hand works at all
r("if (v.out.lost) return v; GS.use(look0);","""if (v.out.lost) return v; await home(); { const c = $('#map canvas'), k0 = m.at().k, x = innerWidth / 2, y = innerHeight / 2, e = (t, id, X) => c.dispatchEvent(new PointerEvent(t, { pointerId: id, pointerType: 'touch', clientX: X, clientY: y, bubbles: true })); c.setPointerCapture = () => {}; e('pointerdown', 901, x - 30); e('pointerdown', 902, x + 30); for (let i = 1; i <= 9; i++) { e('pointermove', 901, x - 30 - i * 5); e('pointermove', 902, x + 30 + i * 5); await new Promise(r => setTimeout(r, 16)); } v.fingers = m.at().k / k0; e('pointerup', 901, x - 75); e('pointerup', 902, x + 75); delete c.setPointerCapture; m.rest(); } GS.use(look0);""")
r("+ `\\nMemory: shapes","+ (window.waitedFor ? `\\nWaited to the limit before ${window.waitedFor}` : '') + (v.fingers ? `\\nTwo-finger zoom: ${v.fingers > 2 ? 'works' : 'BROKEN'} (${v.fingers.toFixed(2)} times)` : '') + `\\nMemory: shapes")
r("graphics error ${m.gl.getError()}","graphics error ${m.gl.getError()}, graphics chip ${String(m.gl.getParameter(m.gl.getExtension('WEBGL_debug_renderer_info')?.UNMASKED_RENDERER_WEBGL || m.gl.RENDERER)).slice(0, 90)}")
open(page,'w').write(s); print('pxv')
