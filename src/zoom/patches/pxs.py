# lighter Styles drawing: the same picture with a quarter to a half of the data each corner carries to the dots. Patterns and border styles are looked up per dot, not carried.
# python3 pxs.py web/us/map-zoom.js [both]   "both" keeps the old way too, switched by window.FAT (for tester pages only)
import sys,re
dst=sys.argv[1]; both=len(sys.argv)>2; s=open(dst).read()
i=s.index("  fillg: [V + "); j=s.index("\n",i); k=s.index("  band: [V + "); e=s.index("  words: [H + ",k)
fat=s[i:j+1].replace("  fillg:","  fillgFat:",1)+s[k:e].replace("  band:","  bandFat:",1)
fillg="""  fillg: [V + 'layout(location=0)in vec2 a;layout(location=1)in float i;uniform sampler2D C;uniform float hv;uniform vec4 hc;uniform vec2 go;uniform sampler2D Y;flat out vec4 c;out vec2 p;void main(){int k=int(i+.5);vec4 t=texelFetch(C,ivec2(k&255,k>>8),0);int g=254-int(t.a*255.+.5);if(g>=0&&g<8){vec4 W=texelFetch(Y,ivec2(g,2),0);t.rgb=mix(t.rgb,W.rgb,W.a);}else g=8;if(abs(i-hv)<.5)t.rgb=mix(t.rgb,hc.rgb,hc.a);c=vec4(t.rgb,float(g));p=a-go;gl_Position=vec4(at(a),0,1);}', H + 'flat in vec4 c;in vec2 p;uniform float al,z,g1,hv;uniform vec4 hc;uniform sampler2D Y;uniform vec4 GP[8];out vec4 o;void main(){vec3 q=c.rgb;int g=int(c.a+.5);if(g<8){vec4 B=texelFetch(Y,ivec2(g,1),0);if(B.x>.5){B.y*=g1;vec4 I=texelFetch(Y,ivec2(g,0),0),h=GP[g];if(hv>=0.)I.rgb=mix(I.rgb,hc.rgb,hc.a);vec2 r=vec2(p.x*h.z+p.y*h.w,p.y*h.z-p.x*h.w)/B.y+h.xy;vec2 e=abs(fract(r)-.5)*B.y*z;float x=B.x<1.5?e.y:B.x<2.5?min(e.x,e.y):length(e);q=mix(q,I.rgb,clamp(B.z*.5+.5-x,0.,1.)*I.a);}}o=vec4(q,1)*al;}'],
"""
band=s[k:e]
def r(a,b):
    global band
    assert band.count(a)==1,(band.count(a),a[:80]); band=band.replace(a,b)
r("out vec2 v;flat out vec4 c0,c1;flat out vec3 s0,s1;","out vec2 v;flat out vec2 G;")
r("c0=texelFetch(Y,ivec2(i,3),0);c1=texelFetch(Y,ivec2(k,3),0);s0=vec3(A.x*f,A.y,A.z*g1);s1=vec3(B.x*f,B.y,B.z*g1);","G=vec2(i,k);float s0=A.x*f,s1=B.x*f;")
band=band.replace("s0.x","s0").replace("s1.x","s1")
r("in vec2 v;flat in vec4 c0,c1;flat in vec3 s0,s1;uniform float al;","in vec2 v;flat in vec2 G;uniform sampler2D Y;uniform float al,f,g1;")
r("vec3 b=v.y>0.?s1:s0;vec4 c=v.y>0.?c1:c0;","int g=int((v.y>0.?G.y:G.x)+.5);vec4 b=texelFetch(Y,ivec2(g,4),0),c=texelFetch(Y,ivec2(g,3),0);b.x*=f;b.z*=g1;")
s=s[:i]+fillg+s[j+1:k]+band+(fat if both else "")+s[e:]
if both:
    for a,b in (("use(dressed() && !L[c.level].plain ? 'fillg' : 'fill')","use(dressed() && !L[c.level].plain ? window.FAT ? 'fillgFat' : 'fillg' : 'fill')"),("const u = use('band')","const u = use(window.FAT ? 'bandFat' : 'band')"),("if (k !== 'band' && k !== 'fillg') prog(k)","if (!/^band|^fillg/.test(k)) prog(k)")):
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open(dst,'w').write(s); print('pxs')
