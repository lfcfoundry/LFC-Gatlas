# px28.py MAP-ZOOM.JS: close-ups fill in on the way in, not all at once after the zoom has stopped
# 1. a finer level that opens during a zoom in is drawn into the next picture ahead at once (before: ready pictures without it counted as good, so it waited for the stop)
# 2. shapes needed on screen now go to the graphics chip before ones that may be needed later
# 3. the picture made when a zoom out begins has a margin, so the next pictures come from it instead of being drawn anew each time
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
sub("const kin = sheets.filter(p => p.era === era && p.b); let p = now, n = 0, due = 0, z = 0; const LEAD = Math.max(100, pace_ * 5);",
"const kin = sheets.filter(p => p.era === era && p.b && !(inn && plainer(p))); let p = now, n = 0, due = 0, z = 0; const LEAD = Math.max(100, pace_ * 5);\n    if (inn && sharpNow() && plainer(now)) { const t = Math.max(LEAD, 200), kt = k * Math.exp((1 - Math.exp(-s * t)) * 1); z = limitK(k * Math.exp(s * t) * REACH * .97); if (z < k * 1.02) z = k * 1.02; if (kin.some(q => q.k / z > .8 && q.k / z < 1.25 && holds(q.b, rectOf(V(k, cx, cy, q.a), q.k, q.a), 8))) return null; due = performance.now() + t; } else")
sub("  const ladder = () => {","  // a picture made before a finer level opened\n  const plainer = p => p.era === era && !!p.b && topW > first && L.some(l => l.i === topW && l.open) && finest(p) < topW;\n  const ladder = () => {")
s=s.replace(", kt = k * Math.exp((1 - Math.exp(-s * t)) * 1);",";")
sub("(act_() && back_(p) ? 30 : 0)","(act_() && back_(p) ? 30 : 0) + (speed[2] > 8e-5 && plainer(p) ? 10 : 0)")
sub("const p = line0.length ? line0.shift() :","const p = line0.length ? line0.splice(Math.max(0, line0.findIndex(q => q.c.want && q.c.state !== 3)), 1)[0] :")
sub("p = newSheet(k, cx, cy); soften = o.rough !== false; const t = task(p, S1, S1);","p = newSheet(k, cx, cy); soften = o.rough !== false; const gx = speed[2] < 0 ? Math.max(0, Math.min((p.pw - 4 - S1[2] + S1[0]) / 2, cv.width * .1)) | 0 : 0, gy = speed[2] < 0 ? Math.max(0, Math.min((p.ph - 4 - S1[3] + S1[1]) / 2, cv.height * .1)) | 0 : 0, B1 = [S1[0] - gx, S1[1] - gy, S1[2] + gx, S1[3] + gy], t = task(p, B1, B1);")
# 2b. and are asked for a little earlier in a quick zoom in
sub("opens(l, c, k * 2.6)","opens(l, c, k * (speed[2] > 3e-4 && pace_ < 30 ? 4 : 2.6))")
# 4. coloring places ahead is counted by the time it takes, not one small group per picture
sub("if (!p) break; p.go(); work_.upload += p.n; room -= (p.w || p.n) + 2e4;","if (!p) break; const tg = p.w ? performance.now() : 0; p.go(); work_.upload += p.n; room -= p.w ? 5e4 + (performance.now() - tg) * 2.5e5 : p.n + 2e4;")
# 5. no second fade when the coarser picture has already faded in
sub("const giveUp = l => {","const giveUp = l => { if (near_ && nearA > .5 && finest(near_) < l.i || sharpNow() && shownSheet && shownSheet.b && finest(shownSheet) < l.i) return;")
open(p,'w').write(s)
