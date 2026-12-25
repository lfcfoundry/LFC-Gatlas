# a new place finishes sooner: while its shapes are still being read, no pictures are made ahead (they would be thrown away), and the picture of this very screen gets a bigger share. python3 px41.py MAP-ZOOM.js
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r(": act ? Math.max(0, slice - work_.urgent * .5) : opening ? 1e9 : calm;",": act ? Math.max(0, slice - work_.urgent * .5) : opening ? 1e9 : calm; if (act || !coming()) idle_ = 0; else if (!opening && main && main.b && main.era === era && same(main) && holds(main.b, S1) && !isLate(main)) { idle_ ||= now; if (now - idle_ < 2500) { room = 0; if (job) { if (job.p !== main && !job.p.b) retire(job.p); job = null; } } } if (!act && !opening && room > 0 && !sharpNow()) room = Math.max(room, 8e4);")
r("let hoverAt = null, spareTime = false;","let idle_ = 0; let hoverAt = null, spareTime = false;")
r("return made || !!job && !m.still; };","return made || !!job && !m.still || idle_ > 0 && now - idle_ < 2500 && !m.still; };")
open(p,'w').write(s); print('px41')
