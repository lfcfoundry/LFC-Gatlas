# Names step back while the map moves fast. python3 -I pxl.py map-zoom.js
# In a swift slide or zoom the numbers and small names fade away together, and no new small ones start.
# Once the map has slowedAt and the screen is all there, they come back together in one soft fade. City names already on the map stay.
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("  const calmSet = { leave: 450,", """  // swift: the map is moving too fast to read. faint: how much the small names show, all of them together
  let peep_ = 0, swift = false, slowedAt = 0, faint = 1; const minor_ = t => t.pr < 1e4 && t.of > first; const holdNames = (now, dt) => { const w = Math.min(W, Hh, 700) / 1e3, v = Math.hypot(vx, vy) * k, z = Math.abs(rate), still = !(moving || to || fly || glide); if (v > w * .9 || z > 1.2e-3) { swift = true; slowedAt = 0; } else if (swift) { if (still || v < w * .35 && z < 4e-4) { slowedAt ||= now; const t = now - slowedAt; if (t > 110 && whole() || t > 2000) { swift = false; m.relay = 1; laid = 0; sweep = null; } } else slowedAt = 0; }
    const was = faint; if (swift) { faint = Math.max(0, faint - dt / 140); if (!faint && was) { for (let i = tags.length - 1; i >= 0; i--) if (minor_(tags[i])) { named.delete(tags[i].key); tags.splice(i, 1); } waitList = waitList.filter(a => !a.facts || !minor_(a.facts)); m.relay = 1; } } else if (faint < 1 && (faint || laid && !sweep && !waitList.length)) faint = Math.min(1, faint + dt / 220); if (!swift) return faint < 1; if (faint) return true; /* waiting: look again now and then, and leave the time to the shapes */ if (still) peep_ ||= setTimeout(() => { peep_ = 0; ask(); }, 120); return false; };
  const calmSet = { leave: 450,""")
r("calmPace(now); let more = false;","calmPace(now); let more = holdNames(now, dt);")
r("if (out) t.a = 1; Object.assign(t, facts,","if (out || !faint && minor_(facts)) t.a = 1; Object.assign(t, facts,")
r("if (out) t.a = 1; Object.assign(t, f,","if (out || !faint && minor_(f)) t.a = 1; Object.assign(t, f,")
r("    n = quiet ? 1e3 : 0; const most = 900;","    const hold = swift && (lvl > first || Math.abs(rate) > 4e-4); n = quiet || hold ? 1e3 : 0; const most = 900;")
r("n = 0; if (!quiet && lvl > first + 1 && km < 90) for (const c of L[lvl - 1].cells) if (c.state === 3 && allowed(lvl - 1)) { const l = L[lvl - 1], d = c.d; for (let i = 0; i < d.N && n < 160; i++) { if ((i & 127)","n = 0; if (!quiet && !hold && lvl > first + 1 && km < 90) for (const c of L[lvl - 1].cells) if (c.state === 3 && allowed(lvl - 1)) { const l = L[lvl - 1], d = c.d; for (let i = 0; i < d.N && n < 160; i++) { if ((i & 127)")
r("const key = p.key ||= 'p' + p[0] + p.x;","const key = p.key ||= 'p' + p[0] + p.x; if (swift && p[3] < 5e4 && !named.has(key)) continue;")
r("      if (t.a >= 1) strip(x, y, w, h, s, 0, 1, 1, 1);","      const D = minor_(t) ? faint : 1; if (!D) continue; if (t.a >= 1) strip(x, y, w, h, s, 0, 1, D, D);")
r("strip(x, y, w, h, s, 0, a0, 1, 1); if (a1 > a0) strip(x, y, w, h, s, a0, a1, 1, a1 < e ? (e - 1) / g : 0);","strip(x, y, w, h, s, 0, a0, D, D); if (a1 > a0) strip(x, y, w, h, s, a0, a1, D, a1 < e ? (e - 1) / g * D : 0);")
open(p,'w').write(s)
