# the melts' two textures are made while the map gets ready, not in the middle of the first zoom. After px25
import sys
dst=sys.argv[1]; s=open(dst).read()
a="if (k === 'pic') prog('melt');"; assert s.count(a)==1
s=s.replace(a,"if (k === 'pic') { prog('melt'); if (o.melt !== false) for (const i of [0, 1]) { gl.bindFramebuffer(gl.FRAMEBUFFER, room_(i).f); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); } gl.bindFramebuffer(gl.FRAMEBUFFER, null); }")
open(dst,'w').write(s); print('px26')
# the number of smoothing samples is asked once at the start: asked in the middle of a zoom, Firefox stops the page until all drawing is done (23 to 47 ms in the cloud)
s=open(dst).read(); a="gl.getParameter(gl.MAX_SAMPLES)"; assert s.count(a)==1; s=s.replace(a,"samples_"); a="  let trip_ = 1,"; assert s.count(a)==1; s=s.replace(a,"  const samples_ = gl.getParameter(gl.MAX_SAMPLES);\n"+a); open(dst,'w').write(s)
# finer places that arrive while the map is zooming out wait until it stops: opening them on the way out was one more flash
s=open(dst).read(); a="if (!l.open && got === w.length) {"; assert s.count(a)==1; s=s.replace(a,"if (!l.open && got === w.length && !(act && speed[2] < -5e-5)) {"); open(dst,'w').write(s)
# the waiting jobs: those nobody needs any more leave in one go, and the nearest is found without sorting the whole line again for each of them.
# Before, a turn in a zoom could sort hundreds of jobs hundreds of times in one picture, and on a slow device it even ran out of stack
s=open(dst).read(); i=s.index("const pump = () => { if (rush()) return;"); j=s.index("\n",i)
assert s[i:j].count("line.sort(")==1
s=s[:i]+"""const pump = () => { if (rush() || !line.length) return; const none = []; line = line.filter(j => j.gone && j.gone() ? (none.push(j), false) : true); for (const j of none) j.no(null);
    for (let w; line.length && crew.reduce((n, q) => n + (q.busy ? 1 : 0), 0) < most_() && (w = crew.find(q => !q.busy));) { let b = 0, r = Infinity; line.forEach((j, i) => { const q = j.rank(); if (q < r) { r = q; b = i; } }); if (r >= 2e5 && crew.length > 2 && crew.reduce((n, q) => n + (q.busy ? 1 : 0), 0) >= crew.length - 1) return; const j = line.splice(b, 1)[0]; if (j.job.url) w = crew.find(q => !q.busy && q.warm === j.job.url) || w; const id = nextJob++; jobs.set(id, j); w.busy = 1; w.postMessage({ id, ...j.job }); } };"""+s[j:]
open(dst,'w').write(s)
