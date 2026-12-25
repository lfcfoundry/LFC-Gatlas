# pxr.py map-zoom.js map-layers.js: Gravity colors ready before they are needed
import sys
def edit(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w').write(s)
# the page's idle moments: places loaded earlier but still in the colors of another look, figure or kind of map are colored a few at a time while the map rests. In a hurry, no more than 7 ms of it per picture for places that are not in view
edit(sys.argv[1],[
 ("let paints = 2; for (const l of L)","let paints = 2; if (!moving && !to && !fly && !glide && ready && !opening && spareTime && !line0.length) { stale_: for (const l of L) if (!l.plain) for (const c of l.cells) if (c.state === 3 && !c.want && !(c.a > 0) && !c.soon && (c.fig !== figKey || c.look !== look)) { more = true; let P = c.pre; if (own) { if (!P || P.look !== look || P.fig !== figKey || P.of !== c.d) P = c.pre = { look, fig: figKey, of: c.d, to: 0, q: new Array(c.d.N) }; for (; P.to < c.d.N && performance.now() - tp < 4; P.to++) P.q[P.to] = own({ level: l.name, id: c.d.ids[P.to], name: c.d.names[P.to], value: valueOf(l, c.d, P.to), x: c.d.mid[P.to * 3], y: c.d.mid[P.to * 3 + 1], box: c.d.box, i: P.to, part: c.P.i }); if (P.to < c.d.N) break stale_; } paint(c); m.early = (m.early || 0) + 1; if (performance.now() - tp > 4) break stale_; } } for (const l of L)"),
])
# the pull without a logarithm and a power for every city: the distance part comes from a table (accurate to about one part in ten million), used for colors only. Tips and totals keep the exact sum
edit(sys.argv[2],[
 ("  const paint = q => { const b = pull(q.part, q.x, q.y); if (b < 0)","""  // far cities by distance: (d + near) to the power h, read from a table between two neighbors
  const f1 = new Float32Array(1), i1 = new Int32Array(f1.buffer); let tab = null, tabOf = '', T0 = 0, wt = new Float64Array(J), flat_ = new WeakMap(); const fast = (p, x, y) => { const near = o.near * o.near, far = o.upTo * o.upTo, h = -o.reach / 2, key = [near, far, h, o.weight].join(); if (key !== tabOf) { tabOf = key; flat_ = new WeakMap(); for (let j = 0; j < J; j++) wt[j] = Math.exp(ln[j]); f1[0] = near; T0 = i1[0] >> 13; f1[0] = far + near; const n = (i1[0] >> 13) - T0 + 3; tab = new Float64Array(n); for (let i = 0; i < n; i++) { i1[0] = T0 + i << 13; tab[i] = Math.pow(f1[0], h); } }
    list = room(p, x, y); let g = flat_.get(list); if (!g) { g = new Float64Array(list.length * 3); for (let i = 0; i < list.length; i++) { const c = centers[list[i]]; g[i * 3] = c.x; g[i * 3 + 1] = c.y; g[i * 3 + 2] = wt[list[i]]; } flat_.set(list, g); } const u = unit(p), u2 = u * u; let sum = 0, best = -1; top = 0; for (let i = 0, n = list.length, e = 0; i < n; i++, e += 3) { const dx = x - g[e], dy = y - g[e + 1], d = (dx * dx + dy * dy) * u2; if (d > far) continue; f1[0] = d + near; const b = i1[0], a = (b >> 13) - T0, t = (b & 8191) / 8192, q = g[e + 2] * (tab[a] + (tab[a + 1] - tab[a]) * t); sum += q; if (q > top) { top = q; best = i; } } if (sum) top /= sum; return best; };
  const paint = q => { const b = o.pick >= 0 ? pull(q.part, q.x, q.y) : fast(q.part, q.x, q.y); if (b < 0)"""),
])
