# asking the graphics side "did that fit?" makes the page wait for everything still in line, so it is asked once the line is empty, never while a place arrives. python3 px10.py web/us/map-zoom.js (after px9)
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("if (gl.getError() === gl.OUT_OF_MEMORY) tighten(); }\n","sure(); }\n")
r("if (!moving && refused < 6 && gl.getError() === gl.OUT_OF_MEMORY) { c.free(); tighten(); return; } c.state = 3;","sure(c); c.state = 3;")
r("  const tighten = () =>","""  let fresh = [], fence = null, asking_ = 0, unsure = false;
  const sure = c => { if (c) fresh.push(c); unsure = true; if (!asking_) asking_ = setTimeout(proof, 250); };
  const proof = () => { asking_ = 0; if (gl.isContextLost()) return;
    if (!fence) { if (!unsure) return; unsure = false; fence = { s: gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0), cells: fresh }; fresh = []; gl.flush(); asking_ = setTimeout(proof, 30); return; }
    if (fence.s && gl.getSyncParameter(fence.s, gl.SYNC_STATUS) !== gl.SIGNALED) { asking_ = setTimeout(proof, 30); return; }
    const f = fence; fence = null; if (f.s) gl.deleteSync(f.s);
    if (gl.getError() === gl.OUT_OF_MEMORY) { if (refused < 6) for (const c of f.cells) if (c.state === 3) { if (job && job.cells.some(q => q[0] === c)) job = null; c.free(); } tighten(); }
    if (unsure) asking_ = setTimeout(proof, 250); };
  const tighten = () =>""")
# an area that is let go takes its waiting uploads with it: one left in line stopped the drawing
r("c.free = () => { for (const q of c.cuts) q.drop();","c.free = () => { for (const l of [line0, later]) for (let i = l.length; i--;) if (l[i].c === c) l.splice(i, 1); for (const q of c.cuts) q.drop();")
open(dst,'w').write(s); print('px10')
