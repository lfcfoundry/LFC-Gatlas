# python3 pxy.py MAP-ZOOM.js (after pxv.py): a striped place is drawn once, color and stripes together, not color first and stripes on top. Plain places stay with 'fill'.
import sys
f=sys.argv[1];s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
i=s.index("  pat: [V + ");j=s.index("  // a border on each side of a line",i)
s=s[:i]+"""  pat: [V + 'layout(location=0)in vec2 a;layout(location=1)in float i;uniform sampler2D C;uniform float gn,hv;uniform vec4 hc;uniform int pm;flat out vec4 c;void main(){int k=int(i+.5);c=texelFetch(C,ivec2(k&255,k>>8),0);int g=254-int(c.a*255.+.5);bool own=abs(float(g)-gn)<.5;if(abs(i-hv)<.5)c.rgb=mix(c.rgb,hc.rgb,hc.a);c.a=own?1.:0.;gl_Position=!own&&g>=0&&g<8&&((pm>>g)&1)==1?vec4(2,2,2,1):vec4(at(a),0,1);}',
    H + 'flat in vec4 c;uniform vec4 I,J,B;uniform vec2 r0;uniform float al;out vec4 o;void main(){vec2 f=gl_FragCoord.xy,r=vec2(dot(J.xy,f),dot(J.zw,f))+r0,e=abs(fract(r)-.5)*B.y;float x=B.x<1.5?e.y:B.x<2.5?min(e.x,e.y):length(e),a=clamp(B.z*.5+.5-x,0.,1.)*I.a*c.a;o=vec4(mix(c.rgb,I.rgb,a),1)*al;}'],
"""+s[j:]
r("hex(t.ink || '#000000', (t.inked ?? 1) * a)","hex(t.ink || '#000000', t.inked ?? 1)")
r("const pats = (o, c, a, from, to, on) => { for (const [g, r] of patOn(c, a, from, to, on)) for","const pats = (o, c, a, list, on) => { const pm = list.reduce((n, q) => n | 1 << q[0], 0); for (const [g, r] of list) for")
r("gl.uniform1f(u.gn, 254 - g);","gl.uniform1f(u.gn, g); gl.uniform1i(u.pm, pm); gl.uniform1f(u.al, a); gl.uniform1f(u.hv, on); gl.uniform4fv(u.hc, hex(...st.hover));")
a=s.index("  const fillCell = ");b=s.index("\n",a);L=s[a:b]
L2=L.replace("on = -9) => { work(o, to - from, 6e4, (i, q) => {","on = -9) => { const list = GR && c.gr ? patOn(c, a, from, to, on) : []; let at = from; const plain = []; for (const [x, y] of list.flatMap(q => { const l = []; for (let j = 0; j < q[1].length; j += 2) l.push([q[1][j], q[1][j + 1]]); return l; }).sort((x, y) => x[0] - y[0])) { if (x > at) plain.push(at, x); if (y > at) at = y; } if (to > at) plain.push(at, to); for (let j = 0; j < plain.length; j += 2) { const from = plain[j]; work(o, plain[j + 1] - from, 6e4, (i, q) => {")
L2=L2.replace("(from + i) * 4); }); if (GR && c.gr) pats(o, c, a, from, to, on); };","(from + i) * 4); }); } if (list.length) pats(o, c, a, list, on); };")
assert L2.count('plain')>3 and L2.count('pats(o, c, a, list')==1
s=s.replace(L,L2);open(f,'w').write(s);print('ok',f)
