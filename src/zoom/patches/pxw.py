# a switch of figure or look is drawn in slices behind the old picture, not in one go: python3 pxw.py web/us/map-zoom.js (after pxs.py)
import sys
p=sys.argv[1]; s=open(p).read()
# the sheet just begun has nothing on it yet, so it must not count as a picture of the new kind
a="(sheets.some(p => p.era === era) || !shownSheet || blown())"; assert s.count(a)==1,s.count(a)
s=s.replace(a,"(sheets.some(p => p.era === era && p.b) || !shownSheet || blown())")
# but it never takes more than about eight frames: a slow device draws bigger pieces instead of showing the old picture for seconds
a=": opening ? 1e9 : calm; while (room > 0) {"; assert s.count(a)==1,s.count(a)
s=s.replace(a,": opening ? 1e9 : calm; if (!act && room > 0 && room < 1e9 && !(main && main.b && main.era === era)) { const l = job || { list: scene(view(), true, cellsFor(view())) }; if (!l.piece) { let q = 0; for (const w of l.list) q += w[0]; l.piece = q / 8; } room = Math.max(room, l.piece); } while (room > 0) {")
open(p,'w').write(s); print('pxw')
