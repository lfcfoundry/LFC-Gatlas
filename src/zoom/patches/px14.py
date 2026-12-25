# under a layer that stands in for the levels, the land is one plain color and marks where the layer may draw: python3 px14.py web/us/map-zoom.js (after px13)
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("  pic: [H + 'uniform vec4 bx","  flat: [H + 'void main(){int m=gl_VertexID;gl_Position=vec4(m==1?3.:-1.,m==2?3.:-1.,0,1);}', H + 'uniform vec4 c;out vec4 o;void main(){o=vec4(c.rgb*c.a,c.a);}'],\n  pic: [H + 'uniform vec4 bx")
r("    for (const c of vis) if (!bare || L[c.level].plain || c.level === first) fillView(o, c, A(c), v);",
"""    if (landOnly) { for (const c of vis) if (L[c.level].plain) fillView(o, c, A(c), v); o.push([0, () => { gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.ALWAYS, 128, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.REPLACE); gl.colorMask(false, false, false, false); }]); for (const c of vis) if (!L[c.level].plain && c.level === first) fillView(o, c, 1, v);
      o.push([0, () => { gl.colorMask(true, true, true, true); gl.stencilFunc(gl.EQUAL, 128, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.KEEP); const u = use('flat'); gl.uniform4f(u.c, ...hex(S.land)); gl.bindVertexArray(none); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.disable(gl.STENCIL_TEST); }]); }
    else for (const c of vis) if (!bare || L[c.level].plain || c.level === first) fillView(o, c, A(c), v);""")
r("  let landOnly = false; const lines = (","  const lines = (")
r("  const extras = []; let bare = false;","  const extras = []; let bare = false, landOnly = false;")
r("tools: { hex, texture, ask,","tools: { hex, texture, ask, /* draw only where there is land */ ashore(on) { if (!on || !bare) { gl.disable(gl.STENCIL_TEST); return; } gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.LEQUAL, 1, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.KEEP); },")
# where the time of a picture goes, for the speed report
r("limit(); plan(); if (ready) openLevels(act());","const t1 = performance.now(); limit(); plan(); if (ready) openLevels(act());")
r("    const tp = performance.now(); let paints = 2;","    const tp = performance.now(); work_.plan = Math.round(tp - t1); let paints = 2;")
r("    if (hushed()) { gl.bind","    const t2 = performance.now(); if (hushed()) { gl.bind")
r("    for (const x of extras) if (x.draw && x.draw(now, dt)) more = true; if (bare) {","    const t3 = performance.now(); work_.map = Math.round(t3 - t2); for (const x of extras) if (x.draw && x.draw(now, dt)) more = true; work_.layer = Math.round(performance.now() - t3); if (bare) {")
r("words: 0, paint: 0, js: 0 };","words: 0, paint: 0, js: 0, plan: 0, map: 0, layer: 0 };")
# time spent taking in loaded shapes between two pictures, for the speed report
r("const crew = Array.from(","let came = [0, 0]; const crew = Array.from(")
r("jobs.delete(e.data.id); w.busy = 0;","jobs.delete(e.data.id); w.busy = 0; const t0 = performance.now(); let turn = 0; const after = f => turn++ < 12 ? Promise.resolve().then(() => after(f)) : f(); after(() => { came[0] += performance.now() - t0; came[1]++; });")
r("    peek() {","    arrived() { const c = came; came = [0, 0]; return c; },\n    peek() {")
open(dst,'w').write(s); print('px14')
