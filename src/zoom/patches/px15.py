# work ahead is paced by the graphics side, not only by the browser's beat: python3 px15.py web/us/map-zoom.js (after px14)
import sys
dst=sys.argv[1]; s=open(dst).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# A browser can ask for 60 pictures a second while the graphics side finishes some of them too late to be shown in time: the map then judders and no count of pictures notices.
# So every moving picture gets a mark, looked at when the next one starts (late) and a little after half a beat (tight)
r("  let roof = 2e5, slow = 0,","""  let mark = null, tight = 0, lateRow = 0; const marked = () => { if (!mark) return 0; const q = mark, done = q.ok || gl.clientWaitSync(q.f, 0, 0) !== gl.TIMEOUT_EXPIRED; gl.deleteSync(q.f); mark = null; q.gone = 1; m.shown_ = (m.shown_ || 0) + 1; if (!done) m.lateShown = (m.lateShown || 0) + 1; return !done ? 2 : q.ok ? 0 : 1; }, setMark = () => { if (o.paced === false) return; const q = mark = { f: gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0), ok: 0, gone: 0 }; gl.flush(); setTimeout(() => { if (!q.gone) q.ok = gl.clientWaitSync(q.f, 0, 0) !== gl.TIMEOUT_EXPIRED ? 1 : 0; }, 9); };
  let roof = 8e4, slow = 0,""")
r("const governor = gap => { if (!(moving || to || fly || glide)) {","const governor = gap => { if (tight === 2) { slice = Math.max(1.5e4, slice * .6); roof = Math.max(3e4, slice * 1.3); zslice = Math.max(3e4, zslice * .7); } else if (tight === 1) { roof = Math.max(3e4, Math.min(roof, slice)); zslice = Math.max(3e4, zslice * .97); } if (!(moving || to || fly || glide)) {")
r("    due = 0; const z0 = k,","    due = 0; tight = marked(); const z0 = k,")
r("governor(gap); worked = made;","governor(gap); if (act()) setMark(); worked = made;")
r("slice = clamp(slice, 2e4, Math.min(2e5, roof));","slice = clamp(slice, 1.5e4, Math.min(2e5, roof));")
# under hexagons the moving map needs no finer shore than the eye can follow
r("landOnly = bare; const list = scene(v, true, cellsFor(v)); landOnly = false;","landOnly = bare; if (bare && act()) hurry = 2.5; const list = scene(v, true, cellsFor(v)); landOnly = false;")
r("coarse(q, k, view()); q.forEach(w => w[1]()); } else if (live)","coarse(q, k, view()); hurry = 1; q.forEach(w => w[1]()); } else if (live)")
open(dst,'w').write(s); print('px15')
