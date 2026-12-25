# levels kept in one file per state, each opened only when it comes into view: python3 px4.py web/us/map-zoom.js
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:140]); s=s.replace(a,b)
r('trial 0.10.0','trial 0.11.0')
r("for (const l of o.levels) if (l.pack) { const q = await run({ index: packJob(l.pack) }, () => -1), B = q.box, n = q.start.length - 1, most = l.pack.places || 4000, cells = l.cells = {}; let g = null; const size = b => (b[2] - b[0]) * (b[3] - b[1]);\n    // the parts a box touches, and the land around them when no part holds all of it\n    const touch = b =>",
  "// the parts a box touches, and the land around them when no part holds all of it\n  const touch = b =>")
r("if (!all) r.unshift(-1); return r; }, list = [];\n","if (!all) r.unshift(-1); return r; };\n  const cut = async (pack, rank = () => -1) => { const q = await run({ index: packJob(pack) }, rank), B = q.box, n = q.start.length - 1, most = pack.places || 4000, cells = {}, list = []; let g = null; const size = b => (b[2] - b[0]) * (b[3] - b[1]);\n")
a=s.index("const cut = async (pack"); b=s.index("l.about = q.about; }",a); t=s[a:b]; assert t.count("l.pack.whole")==3,t.count("l.pack.whole"); s=s[:a]+t.replace("l.pack.whole","pack.whole")+"return { cells, about: q.about }; };\n  // each: one file per state. A door stands for a file until it is needed, then its own cells take its place\n  for (const l of o.levels) if (l.pack) { if (l.pack.each) { l.cells = {}; for (const e of l.pack.each) { const on = touch(e.box), p = on.find(i => i >= 0) ?? -1; l.cells['door ' + e.file] = { door: { ...l.pack, each: null, file: e.file }, part: p, box: p >= 0 ? PARTS[p].fit : e.box, typical: 1e3, places: 1 }; } } else Object.assign(l, await cut(l.pack)); }"+s[b+len("l.about = q.about; }"):]
r("const cellBox = async () => { const list = [], back = []; for (const l of L) for (const c of l.all) if (c.box)","const cellBox = async (of = L.flatMap(l => l.all)) => { const list = [], back = []; for (const c of of) if (c.box)")
r("const l = L[c.level]; return c.groups ? { geo: { ...packJob(l.pack), groups: c.groups, upper: l.pack.upper }","const l = L[c.level]; return c.groups ? { geo: { ...packJob(c.pack || l.pack), groups: c.groups, upper: l.pack.upper }")
r("  const get = c => { if (c.state || !c.P.on) return;","""  const enter = async c => { c.state = 1; const l = L[c.level]; try { const q = await cut(c.door, () => (c.want ? -1 : 1e6) + far(c)), made = Object.entries(q.cells).map(([id, n]) => Object.assign(n, { id: c.door.file + ' ' + id, pack: c.door, level: c.level, state: 0, a: 0, seen: 0, P: partOf(n.part) })); await cellBox(made); l.all = l.all.filter(n => n !== c).concat(made); l.cells = l.all.filter(n => n.P.on); ask(); } catch (e) { c.state = 9; m.errors.push(c.id + ' ' + (e && e.message)); o.onerror && o.onerror(e); } };
  const get = c => { if (c.state || !c.P.on) return; if (c.door) return enter(c);""")
# a file without one of the columns still draws; that figure is blank there
r("[use.length ? G.rows(at, use) : {},","[use.length ? G.rows(at, use.filter(n => G.columns[n])).then(T => { for (const n of use) T[n] ||= new Float32Array(W).fill(NaN); return T; }) : {},")
# a layer may lay part of itself into the ready pictures (flat), so it costs nothing while the map moves
r("    // the coarsest borders stay on top of everything\n","    for (const e of extras) if (e.flat) e.flat(o, v, within);\n    // the coarsest borders stay on top of everything\n")
# a finger on the map stops the spare work at once, and the first moments of a move get the whole machine
r("let room = m.still ||","let room = m.still || now < hush ||")
r("  const line0 = [], later = [];","  let hush = 0; const line0 = [], later = [];")
r("if (fingers.size === 1) { moved = 0; trail =","hush = performance.now() + 400; if (fingers.size === 1) { moved = 0; trail =")
r("if (moved > 5) { if (!moving) { moving = 1; tell(null); m.gaps.length = 0; last = 0; }","if (moved > 5) { if (!moving) { moving = 1; hush = performance.now() + 50; tell(null); m.gaps.length = 0; last = 0; }")
# a list may carry each file's size and first map of its pieces: two answers from the server instead of five
r("Geo.open(src, { head: 16384, keep: 16e6 })","Geo.open(src, { head: 16384, keep: 16e6, index: file.index })")
r("{ groups: g.groups }), c2","{ groups: g.groups, ...(g.file.index ? { numbers: true, rush: true } : {}) }), c2")
# four corners per piece of line instead of six
r("void main(){int n=gl_VertexID/6,m=gl_VertexID%6;vec4 s=texelFetch(C,ivec2(n&2047,n>>11),0);vec2 q=vec2(m==1||m==3||m==4?1:0,m==2||m==4||m==5?1:-1);","uniform int b0;void main(){int n=(gl_VertexID>>2)+b0,m=gl_VertexID&3;vec4 s=texelFetch(C,ivec2(n&2047,n>>11),0);vec2 q=vec2(m&1,(m&2)-1);")
a=s.index("  let quads = null; const QN = 8192;"); b=s.index("\n",a); quad=s[a:b]; s=s[:a]+s[b+1:]
a=s.index("    if (!quads) {"); b=s.index("\n",a); make=s[a:b]; s=s[:a]+s[b+1:]
r("  const lines = (o, t, n, wd, c, r) =>",quad+"\n  const corners = () => {"+make.strip().replace("if (!quads) {","if (!quads) {",1)+" return quads; };\n  const lines = (o, t, n, wd, c, r) =>")
r("if (r) { for (let j = 0; j < r.length; j += 2) work(o, r[j + 1] - r[j], 3e4, (i, q) => { const u = use('line'); gl.uniform1f(u.w, wd); gl.uniform4fv(u.c, c); gl.bindTexture(gl.TEXTURE_2D, t); gl.bindVertexArray(none); gl.drawArrays(gl.TRIANGLES, r[j] + i, q); }); return; } work(o, n * 6, 3e4, (i, q) => { const u = use('line'); gl.uniform1f(u.w, wd); gl.uniform4fv(u.c, c); gl.bindTexture(gl.TEXTURE_2D, t); gl.bindVertexArray(none); gl.drawArrays(gl.TRIANGLES, i, q); }); };",
  "const q = r || [0, n * 6]; for (let j = 0; j < q.length; j += 2) work(o, q[j + 1] - q[j], 3e4, (i, l) => { const u = use('line'); gl.uniform1f(u.w, wd); gl.uniform4fv(u.c, c); gl.uniform1i(u.b0, (q[j] + i) / 6); gl.bindTexture(gl.TEXTURE_2D, t); gl.bindVertexArray(corners()); gl.drawElements(gl.TRIANGLES, l, gl.UNSIGNED_SHORT, 0); gl.bindVertexArray(none); }); };")
r("gl.bindVertexArray(quads); gl.drawElements","gl.bindVertexArray(corners()); gl.drawElements")
open(dst,'w').write(s)
