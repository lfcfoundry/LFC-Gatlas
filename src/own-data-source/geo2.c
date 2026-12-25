// Trial reader for the "geo" part. Copyright (c) 2026 LFC Foundry. MIT License. Uses zstd (BSD license) to unsqueeze.
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#define ZSTD_STATIC_LINKING_ONLY
#include "zstd.h"
#include <wasm_simd128.h>
#define EX(n) __attribute__((export_name(#n)))
extern unsigned char __heap_base;static uint32_t brk_=0;
EX(alloc) void*alloc_(uint32_t n){if(!brk_)brk_=((uint32_t)&__heap_base+15)&~15u;uint32_t p=brk_,e=p+n;if(e<p)__builtin_trap();uint32_t have=__builtin_wasm_memory_size(0)*65536u;if(e>have&&__builtin_wasm_memory_grow(0,(e-have+65535)>>16)==(unsigned long)-1)__builtin_trap();brk_=(e+15)&~15u;return(void*)p;}
EX(mark) uint32_t mark(void){alloc_(0);return brk_;}
EX(release) void release(uint32_t b){brk_=b;}
void*malloc(size_t n){return alloc_(n);}void free(void*p){(void)p;}void*calloc(size_t a,size_t b){void*p=alloc_(a*b);memset(p,0,a*b);return p;}
void*memcpy(void*d,const void*s,size_t n){__builtin_memcpy(d,s,n);return d;}void*memmove(void*d,const void*s,size_t n){__builtin_memmove(d,s,n);return d;}void*memset(void*d,int v,size_t n){__builtin_memset(d,v,n);return d;}
static ZSTD_DCtx*dc;
EX(init) void init(void){dc=ZSTD_createDCtx();}
EX(unz) uint32_t unz(void*d,uint32_t dn,const void*s,uint32_t sn){if(!dc)dc=ZSTD_createDCtx();size_t r=ZSTD_decompressDCtx(dc,d,dn,s,sn);return ZSTD_isError(r)?0xffffffffu:(uint32_t)r;}
static uint32_t ct[8][256];
EX(crc) uint32_t crc(const uint8_t*p,uint32_t n){if(!ct[0][1]){for(uint32_t i=0;i<256;i++){uint32_t c=i;for(int k=0;k<8;k++)c=(c&1)?0xEDB88320u^(c>>1):c>>1;ct[0][i]=c;}for(int i=0;i<256;i++)for(int t=1;t<8;t++)ct[t][i]=(ct[t-1][i]>>8)^ct[0][ct[t-1][i]&255];}
 uint32_t c=~0u;while(n>=8){uint32_t a,b;__builtin_memcpy(&a,p,4);__builtin_memcpy(&b,p+4,4);a^=c;c=ct[7][a&255]^ct[6][(a>>8)&255]^ct[5][(a>>16)&255]^ct[4][a>>24]^ct[3][b&255]^ct[2][(b>>8)&255]^ct[1][(b>>16)&255]^ct[0][b>>24];p+=8;n-=8;}while(n--)c=(c>>8)^ct[0][(c^*p++)&255];return~c;}
static inline uint32_t vr(const uint8_t**p){uint32_t v=*(*p)++;if(v<128)return v;v&=127;int s=7;for(;;){uint32_t b=*(*p)++;v|=(b&127)<<s;if(b<128)return v;s+=7;}}
static inline int32_t uz(uint32_t v){return(int32_t)(v>>1)^-(int32_t)(v&1);}
typedef struct{const uint8_t*r;uint64_t bit;}BR;
static inline uint32_t num(BR*b,uint32_t w){if(w<2)return w;uint64_t v;__builtin_memcpy(&v,b->r+(b->bit>>3),8);v>>=b->bit&7;b->bit+=w-1;return(uint32_t)(v&((1ull<<(w-1))-1))|(1u<<(w-1));}
#define SEC(raw,k,n) ({const uint32_t*h_=(const uint32_t*)(raw);const uint8_t*p_=(const uint8_t*)(raw)+4*(n);for(int i_=0;i_<(k);i_++)p_+=h_[i_];p_;})

// ---- code tables ----
static void untight(void);
static uint16_t(*KG)[256];static uint32_t(*KJ)[2048];static const uint8_t*mapG,*mapJ;static double*steps;static uint32_t nSteps;
EX(head) uint32_t head(const uint8_t*raw,uint32_t ns){untight();const uint32_t*n=(const uint32_t*)SEC(raw,0,ns);uint32_t ng=n[7],nj=n[8];nSteps=n[9];steps=alloc_(8*nSteps+8);__builtin_memcpy(steps,SEC(raw,1,ns),8*nSteps);mapG=SEC(raw,2,ns);mapJ=SEC(raw,3,ns);
 KG=alloc_(512*ng);KJ=alloc_(8192*nj);memset(KG,0,512*ng);memset(KJ,0,8192*nj);const uint8_t*p=SEC(raw,4,ns);for(uint32_t t=0;t<ng+nj;t++){uint32_t k=vr(&p),c=0,pl=0,MX=t<ng?8:11;for(uint32_t i=0;i<k;i++){uint32_t s=p[0]<<8|p[1],l=p[2];p+=3;if(l>MX||l<pl||!l)return 1;c<<=l-pl;pl=l;uint32_t r=0;for(uint32_t b=0;b<l;b++)if(c>>b&1)r|=1u<<(l-1-b);if(r>>MX)return 2;for(uint32_t q=r;q<(1u<<MX);q+=1u<<l){if(t<ng)KG[t][q]=s<<4|l;else{uint32_t a=s>>5,b=s&31;KJ[t-ng][q]=l|a<<8|b<<16;}}c++;}}
 return 0;}
#include "tight.h"
#include "body.h"
#include "dots.h"
#include "links.h"
// ---- tight files: code tables shared by the whole file (0 fine outlines, 1 blocks, 2 numbers) ----
static Set TS[3];static void untight(void){TS[0].tab=TS[1].tab=TS[2].tab=0;}static const uint8_t*plan_;static uint32_t nplan;
EX(tables) uint32_t tables(const uint8_t*raw,uint32_t ns,uint32_t which){const uint8_t*p=SEC(raw,4,ns),*e=p+((const uint32_t*)raw)[4];if(e-p<4||p[0]!='T'||p[1]!='G'||p[2]!='T'||p[3]!='1')return 1;p+=4;static const uint32_t need[2]={KDET,KBODY};for(uint32_t w=0;w<3;w++){uint32_t nk,nT;if(e-p<8)return 2;__builtin_memcpy(&nk,p,4);__builtin_memcpy(&nT,p+4,4);p+=8;if(nk>1u<<24||nT>256||(uint64_t)(e-p)<nk+256ull*nT||w<2&&nk!=need[w])return 3;
  if(which>>w&1){for(uint32_t i=0;i<nk;i++)if(p[i]>=nT)return 4;uint32_t*T=alloc_((nT<<(PB+2))+8);const uint8_t*f=p+nk;for(uint32_t t=0;t<nT;t++){uint32_t at=0;for(uint32_t s=0;s<128;s++,f+=2){uint32_t q=f[0]|f[1]<<8;if(at+q>(1u<<PB))return 5;uint32_t v=s|q<<8;for(uint32_t i=0;i<q;i++)T[(t<<PB)+at++]=v|i<<20;}if(at!=(1u<<PB))return 6;}TS[w].map=p;TS[w].tab=T;}
  p+=nk+256*nT;}if(!TS[0].tab)TS[0].tab=(const uint32_t*)8;plan_=p;nplan=(e-p)/4;if(which&4)for(uint32_t i=0;i<nplan;i++){if(p[4*i]>=nplan||p[4*i+1]<254&&p[4*i+1]>=nplan||p[4*i+3]<254&&p[4*i+3]>=nplan)return 7;}return 0;}
// opens one block / the numbers of one block into the plain layout. 0 = fine
EX(unb) uint32_t unb(const BI*B,const uint8_t*s,uint32_t len,uint8_t*raw,uint32_t cap){CO c;start(&c,TS+1,s,len);uint32_t e=body(&c,B,steps,raw,cap);return e?e:c.x!=65536?99:0;}
EX(unn) uint32_t unn(uint32_t n,const uint8_t*s,uint32_t len,uint8_t*raw,uint32_t cap,uint32_t last,uint32_t*got){{uint32_t q;__builtin_memcpy(&q,s,4);if(q==0xFD2FB528u){*got=cap;return unz(raw,cap,s,len)==cap?0:98;}}CO c;start(&c,TS+2,s,len);if(last>nplan)last=nplan;uint32_t e=nums(&c,n,nplan,plan_,raw,cap,last,got);return e?e:last==nplan&&c.x!=65536?99:0;}
// ---- blocks of places: outlines and line ends ----
static uint32_t*perm,*ps,*rs,*ls,*rf;static uint32_t nP,nPoly,nRing,nRef,nOwn,nC;static int32_t*E;static uint8_t*gid;static int32_t*ph;static int32_t*X;static uint32_t*st;static int32_t*lab;static uint16_t*area;static int32_t*pbox;static int32_t*par[3];static int nU;static uint32_t nPt;
EX(out) uint32_t out(uint32_t k){switch(k){case 0:return(uint32_t)perm;case 1:return(uint32_t)ps;case 2:return(uint32_t)rs;case 3:return(uint32_t)ls;case 4:return(uint32_t)rf;case 5:return nPoly;case 6:return nRing;case 7:return nRef;case 8:return(uint32_t)X;case 9:return(uint32_t)st;case 10:return nC;case 11:return nPt;case 12:return nP;}return 0;}
typedef struct{const uint8_t*raw;uint32_t p,l0,l1,loc,polys;int32_t bx[4];}Blk;
static uint32_t SLIM;EX(slim) void slim(uint32_t v){SLIM=v;}
EX(shapes) uint32_t shapes(const Blk*B,uint32_t nB,uint32_t open){
 uint32_t sp=0,sq=0,sr=0,sf=0,so=0,sx=0,ml=0;for(uint32_t b=0;b<nB;b++){const uint32_t*h=(const uint32_t*)B[b].raw;sp+=B[b].p;sq+=B[b].polys;sr+=h[3];sf+=h[4];so+=B[b].l1-B[b].l0;sx+=B[b].loc-(B[b].l1-B[b].l0);if(B[b].loc>ml)ml=B[b].loc;}
 perm=alloc_(4*sp+4);lab=alloc_(12*sp+4);area=alloc_(2*sp+4);pbox=alloc_(16*sp+4);nU=0;for(int u=0;u<3;u++){par[u]=alloc_(4*sp+4);if(nB&&((const uint32_t*)B[0].raw)[29+u])nU=u+1;}ps=alloc_(4*sp+4);rs=alloc_(4*sq+4);ls=alloc_(4*sr+4);rf=alloc_(4*sf+4);E=alloc_(16*(so+sx)+16);gid=alloc_(so+1);ph=alloc_(8*so+8);nOwn=so;uint32_t cx=so;uint32_t P=0,Q=0,R=0,F=0,cb=0;
 uint32_t*lc=alloc_(4*ml+4);int32_t*N=alloc_(16*ml+16);uint32_t*base=alloc_(4*nB+4);{uint32_t c=0;for(uint32_t b=0;b<nB;b++){base[b]=c;c+=B[b].l1-B[b].l0;}}
 for(uint32_t b=0;b<nB;b++){const uint8_t*raw=B[b].raw;const uint8_t*p0=SEC(raw,0,32),*p1=SEC(raw,1,32),*p2=SEC(raw,2,32),*p3=SEC(raw,3,32),*p4=SEC(raw,4,32),*p5=SEC(raw,5,32),*wa=SEC(raw,6,32),*wb=SEC(raw,7,32),*gs=SEC(raw,9,32),*gp=SEC(raw,10,32),*nd=SEC(raw,11,32);BR br={SEC(raw,8,32),0};int hg=((const uint32_t*)raw)[9]>0;
  uint32_t own=B[b].l1-B[b].l0;int32_t*PH=ph+2*cb;for(uint32_t i=0;i<own;i++){uint32_t g=hg?gs[i]:0;gid[cb+i]=g;if(g){PH[2*i]=uz(vr(&gp));PH[2*i+1]=uz(vr(&gp));}}
  int32_t l=0,lx=B[b].l0,kx=0,ky=0;uint32_t nl=0,no=0,nn=0;
#define SAY(G,q) {uint32_t h=vr(&nd);if(h){if(h>nn)return 4;kx=N[2*(nn-h)];ky=N[2*(nn-h)+1];}else{uint32_t u_=num(&br,*wa++),v_=num(&br,*wb++);if(G){double s=steps[(gid[q]&127)-1];kx=(int32_t)__builtin_floor(E[4*(q)]+ph[2*(q)]/64.+uz(u_)*s+.5);ky=(int32_t)__builtin_floor(E[4*(q)+1]+ph[2*(q)+1]/64.+uz(v_)*s+.5);}else{kx+=uz(u_);ky+=uz(v_);}if(nn>=2*B[b].loc)return 5;N[2*nn]=kx;N[2*nn+1]=ky;nn++;}}
  for(uint32_t i=0;i<B[b].p;i++){l+=uz(vr(&p0));perm[P]=l;ps[P++]=Q;for(uint32_t np=vr(&p1);np--;){rs[Q++]=R;for(uint32_t nr=vr(&p2);nr--;){ls[R++]=F;uint32_t na=vr(&p3);int32_t pv=-1,fx=0,fy=0;
    for(uint32_t j=0;j<na;j++){uint32_t v=vr(&p4),li,bw,c;if(v<2){li=nl++;if(li>=B[b].loc)return 1;int kn=1;if(!v){bw=0;if(no>=own)return 2;c=cb+no++;}else{uint32_t x=vr(&p5);bw=x&1;lx+=uz(x>>1);uint32_t a=0,z=nB;while(a+1<z){uint32_t m=(a+z)>>1;if(B[m].l0<=(uint32_t)lx)a=m;else z=m;}if((uint32_t)lx>=B[a].l0&&(uint32_t)lx<B[a].l1){c=base[a]+lx-B[a].l0;kn=0;}else c=cx++;}
      lc[li]=c;int32_t tmp[4],*e=E+4*c;(void)kn;if(!j)SAY(0,0);int32_t sx_=kx,sy_=ky;if(!v){e[0]=kx;e[1]=ky;}if(!j){fx=kx;fy=ky;}
      if(j==na-1&&!open){kx=fx;ky=fy;}else{int say=1;if(j<na-1){const uint8_t*pk=p4;uint32_t w=vr(&pk);if(w>=2){w-=2;uint32_t q=(int32_t)nl-1+uz(w>>1);if(q!=li){if(q>=nl)return 3;int32_t*g=E+4*lc[q]+((w&1)?2:0);kx=g[0];ky=g[1];say=0;}}}if(say)SAY(!v&&(gid[c]&128),c);}
      if(bw){e[2]=sx_;e[3]=sy_;e[0]=kx;e[1]=ky;}else{e[0]=sx_;e[1]=sy_;e[2]=kx;e[3]=ky;}pv=-1;}
     else{v-=2;li=(pv>=0?pv-1:(int32_t)nl-1)+uz(v>>1);if(li>=nl)return 3;bw=v&1;pv=li;c=lc[li];int32_t*g=E+4*c+(bw?0:2);if(!j){int32_t*f=E+4*c+(bw?2:0);fx=f[0];fy=f[1];}kx=g[0];ky=g[1];}
     rf[F++]=2*c+bw;}}}}
  {uint32_t P0=P-B[b].p;if(SLIM&&((const uint32_t*)raw)[28]){/* label records kept by kind; a box is its difference from the corner points */const uint32_t n=B[b].p;const uint8_t*q=SEC(raw,28,32),*z=q+((const uint32_t*)raw)[28]-6*n,*qx=q+2*n,*qy=qx;for(uint32_t i=0;i<n;i++)vr(&qy);const int32_t*x_=B[b].bx;double W=x_[2]-x_[0],H=x_[3]-x_[1];if(W<1)W=1;if(H<1)H=1;double w=(x_[2]-x_[0])/255.,h=(x_[3]-x_[1])/255.;for(uint32_t i=0;i<n;i++){uint32_t t=P0+i,f=rf[ls[rs[ps[t]]]];int32_t*e=E+4*(f>>1)+((f&1)?2:0);uint32_t ex=q[i],r=q[n+i];int32_t x=uz(vr(&qx)),y=uz(vr(&qy));lab[3*t]=e[0]+x*(1<<ex);lab[3*t+1]=e[1]+y*(1<<ex);lab[3*t+2]=r<<ex;area[t]=z[i]|z[n+i]<<8;
    int32_t a0=2147483647,a1=a0,a2=-a0,a3=-a0;uint32_t q1=t+1<P?ps[t+1]:Q;for(uint32_t g=ps[t];g<q1;g++){uint32_t r1=g+1<Q?rs[g+1]:R;for(uint32_t k=rs[g];k<r1;k++){uint32_t f1=k+1<R?ls[k+1]:F;for(uint32_t m=ls[k];m<f1;m++){int32_t*c=E+4*(rf[m]>>1);for(int j=0;j<4;j+=2){if(c[j]<a0)a0=c[j];if(c[j]>a2)a2=c[j];if(c[j+1]<a1)a1=c[j+1];if(c[j+1]>a3)a3=c[j+1];}}}}
    pbox[4*t]=x_[0]+(int32_t)__builtin_floor((__builtin_floor((a0-x_[0])/W*255)-z[2*n+i])*w);pbox[4*t+1]=x_[1]+(int32_t)__builtin_floor((__builtin_floor((a1-x_[1])/H*255)-z[3*n+i])*h);pbox[4*t+2]=x_[2]-(int32_t)__builtin_floor((__builtin_floor((x_[2]-a2)/W*255)-z[4*n+i])*w);pbox[4*t+3]=x_[3]-(int32_t)__builtin_floor((__builtin_floor((x_[3]-a3)/H*255)-z[5*n+i])*h);}}
   else if(((const uint32_t*)raw)[28]){const uint8_t*q=SEC(raw,28,32);for(uint32_t i=P0;i<P;i++){uint32_t f=rf[ls[rs[ps[i]]]];int32_t*e=E+4*(f>>1)+((f&1)?2:0);uint32_t ex=*q++,r=*q++;int32_t x=uz(vr(&q)),y=uz(vr(&q));lab[3*i]=e[0]+x*(1<<ex);lab[3*i+1]=e[1]+y*(1<<ex);lab[3*i+2]=r<<ex;area[i]=q[0]|q[1]<<8;const int32_t*x_=B[b].bx;double w=(x_[2]-x_[0])/255.,h=(x_[3]-x_[1])/255.;pbox[4*i]=x_[0]+(int32_t)__builtin_floor(q[2]*w);pbox[4*i+1]=x_[1]+(int32_t)__builtin_floor(q[3]*h);pbox[4*i+2]=x_[2]-(int32_t)__builtin_floor(q[4]*w);pbox[4*i+3]=x_[3]-(int32_t)__builtin_floor(q[5]*h);q+=6;}}
   for(int u=0;u<nU;u++){const uint8_t*q=(const uint8_t*)raw+4*32;for(int i=0;i<29+u;i++)q+=((const uint32_t*)raw)[i];int32_t l=0;for(uint32_t i=P0;i<P;i++){l+=uz(vr(&q));par[u][i]=l;}}}
  if(no!=own)return 6;cb+=own;}
 ps[P]=Q;rs[Q]=R;ls[R]=F;nP=P;nPoly=Q;nRing=R;nRef=F;nC=cx;return 0;}
// ---- detail: groups of lines, each worked through all its levels in a small work area ----
static inline uint32_t bl(uint32_t v){return v?32-__builtin_clz(v):0;}
static inline uint32_t dist(int32_t a,int32_t b){uint32_t x=a<0?-(uint32_t)a:a,y=b<0?-(uint32_t)b:b;return x>y?x:y;}
static inline uint64_t peek(const uint8_t*p,uint64_t bit){uint64_t v;__builtin_memcpy(&v,p+(bit>>3),8);return v>>(bit&7);}
static inline uint32_t low(uint64_t v,uint32_t n){return(uint32_t)(v&((1ull<<n)-1));}
#define I32(x) __builtin_wasm_trunc_saturate_s_i32_f64(x)
static double RC[256];
typedef struct{uint32_t c0,c1;uint32_t seg[12],len[12];}Grp;
EX(detail) uint32_t detail(const Grp*g,uint32_t nG,uint32_t top){
 if(!RC[1])for(int i=1;i<256;i++)RC[i]=1./i;uint32_t tot=2*nC,mx=0,ml=0;for(uint32_t i=0;i<nG;i++){uint32_t s=2*(g[i].c1-g[i].c0);if(g[i].c1-g[i].c0>ml)ml=g[i].c1-g[i].c0;for(uint32_t k=0;k<top;k++)if(g[i].len[k]){const uint8_t*p=(const uint8_t*)g[i].seg[k];if(!TS[0].tab){if((crc(p+2,g[i].len[k]-2)&0xffff)!=(p[0]|p[1]<<8u))return 1;p+=2;}uint32_t n=vr(&p);s+=n;tot+=n;}if(s>mx)mx=s;}
 X=alloc_(8*tot+16);st=alloc_(4*nC+4);int32_t*W[2]={alloc_(8*mx+16),alloc_(8*mx+16)};uint32_t*cn=alloc_(4*ml+4);uint32_t at=0,done=0;
#define FILL(to) for(;done<(to);done++){st[done]=at;X[2*at]=E[4*done];X[2*at+1]=E[4*done+1];X[2*at+2]=E[4*done+2];X[2*at+3]=E[4*done+3];at+=2;}
 for(uint32_t i=0;i<nG;i++){uint32_t c0=g[i].c0,n=g[i].c1-c0;FILL(c0);int cu=0;int32_t*I=W[0];
  for(uint32_t a=0;a<n;a++){int32_t*e=E+4*(c0+a);cn[a]=1;uint32_t q=gid[c0+a]&127;if(q){double s=steps[q-1],ox=e[0]+ph[2*(c0+a)]/64.,oy=e[1]+ph[2*(c0+a)+1]/64.;I[4*a]=(int32_t)__builtin_floor((e[0]-ox)/s+.5);I[4*a+1]=(int32_t)__builtin_floor((e[1]-oy)/s+.5);I[4*a+2]=(int32_t)__builtin_floor((e[2]-ox)/s+.5);I[4*a+3]=(int32_t)__builtin_floor((e[3]-oy)/s+.5);}else __builtin_memcpy(I+4*a,e,16);}
  if(TS[0].tab)for(uint32_t k=0;k<top;k++){if(!g[i].len[k])continue;const uint8_t*p=(const uint8_t*)g[i].seg[k],*e=p+g[i].len[k];CO c;uint64_t hs=0;c.left=vr(&p);start(&c,TS,p,e-p);const int32_t*I=W[cu];int32_t*O=W[cu^1];for(uint32_t a=0;a<n;a++){uint32_t c1=stepline(&c,k+1,(gid[c0+a]&127)?1:0,cosd_(E[4*(c0+a)+1]),I,cn[a],O);I+=2*cn[a]+2;cn[a]=c1;hs=sum_(hs,O,c1+1);O+=2*c1+2;}
   uint32_t rz=(c.bit+7)>>3;if(c.left||c.p+rz!=e||c.x!=(65536|((crc(e-rz,rz)^sum16(hs))&0xffff)))return 1;cu^=1;}
  else for(uint32_t k=0;k<top;k++){if(!g[i].len[k])continue;const uint8_t*p=(const uint8_t*)g[i].seg[k]+2;vr(&p);uint64_t bit=0;uint32_t zr=0;const uint8_t*mg=mapG+64*(k+1),*mj=mapJ+64*(k+1);const int32_t*I=W[cu];int32_t*O=W[cu^1];
   for(uint32_t a=0;a<n;a++){uint32_t gd=(gid[c0+a]&127)?32:0,left=cn[a],tot2=left;int32_t cx=I[0],cy=I[1];O[0]=cx;O[1]=cy;O+=2;I+=2;
    while(left){if(zr){uint32_t t=zr<left?zr:left;zr-=t;left-=t;if(t<4)for(uint32_t z=0;z<2*t;z++)O[z]=I[z];else __builtin_memcpy(O,I,8*t);O+=2*t;I+=2*t;cx=O[-2];cy=O[-1];continue;}
     int32_t ex=I[0],ey=I[1];uint64_t v=peek(p,bit);uint32_t s=KG[mg[gd+bl(dist(ex-cx,ey-cy))]][v&255];uint32_t l=s&15;s>>=4;bit+=l;if(s>=28){zr=s==33?0xffffffffu:1u<<(2*(s-27));continue;}
     if(s>15){uint32_t w=s-16;v>>=l;s=16+(w>1?(1u<<(w-1)|low(v,w-1)):w);if(w>1)bit+=w-1;}
     tot2+=s;for(uint32_t m=s+1;m>1;m--){int32_t DX=ex-cx,DY=ey-cy;uint32_t ax=DX<0?-(uint32_t)DX:DX,ay=DY<0?-(uint32_t)DY:DY;uint64_t v=peek(p,bit);uint32_t t=KJ[mj[gd+bl(ax>ay?ax:ay)]][v&2047];uint32_t l=t&15,wa=t>>8&31,wb=t>>16&31,la=wa-(wa!=0),lb=wb-(wb!=0);v>>=l;bit+=l;uint32_t ua=(1u<<wa>>1)|low(v,la);bit+=la;if(__builtin_expect(l+la+lb>56,0))v=peek(p,bit);else v>>=la;uint32_t ub=(1u<<wb>>1)|low(v,lb);bit+=lb;
      /* the longer side first, no branches: A/m by a ready 1/m (the tiny extra only settles exact halves the way a real division does) */
      uint32_t sw=ay>ax;int32_t A=sw?DY:DX,B_=sw?DX:DY,da=uz(ua)+I32(__builtin_floor((double)A*(m<256?RC[m]:1./m)+(.5+1e-9))),db=uz(ub)+I32(__builtin_floor((double)da*(double)B_/(double)A+.5));
      cx+=sw?db:da;cy+=sw?da:db;O[0]=cx;O[1]=cy;O+=2;}
     cx=ex;cy=ey;O[0]=cx;O[1]=cy;O+=2;I+=2;left--;}
    cn[a]=tot2;}
   cu^=1;}
  I=W[cu];for(uint32_t a=0;a<n;a++,done++){st[done]=at;uint32_t c=cn[a]+1;int32_t*o=X+2*at;uint32_t q=gid[done]&127;if(q){int32_t*e=E+4*done;double s=steps[q-1],ox=e[0]+ph[2*done]/64.+.5,oy=e[1]+ph[2*done+1]/64.+.5;v128_t vo=wasm_f64x2_make(ox,oy),vs=wasm_f64x2_splat(s);for(uint32_t z=0;z<c;z++)wasm_v128_store64_lane(o+2*z,wasm_i32x4_trunc_sat_f64x2_zero(wasm_f64x2_floor(wasm_f64x2_add(vo,wasm_f64x2_mul(wasm_f64x2_convert_low_i32x4(wasm_v128_load64_zero(I+2*z)),vs)))),0);o[0]=e[0];o[1]=e[1];o[2*c-2]=e[2];o[2*c-1]=e[3];}else __builtin_memcpy(o,I,8*c);I+=2*c;at+=c;}}
 FILL(nC);st[nC]=at;nPt=at;return 0;}
// ---- the same work shared out to helpers: room() lays out the result, a helper runs job() then detail() on its own lines ----
// at[i] = first point of group i, at[nG] = all points. 1 = damaged
EX(room) uint32_t room(const Grp*g,uint32_t nG,uint32_t top,uint32_t*at){uint64_t t=0;uint32_t d=0;for(uint32_t i=0;i<nG;i++){if(g[i].c0<d||g[i].c1<g[i].c0||g[i].c1>nC)return 1;t+=2ull*(g[i].c0-d);at[i]=t;t+=2ull*(g[i].c1-g[i].c0);d=g[i].c1;for(uint32_t k=0;k<top;k++)if(g[i].len[k]){const uint8_t*p=(const uint8_t*)g[i].seg[k]+(TS[0].tab?0:2);uint32_t n=vr(&p);if(n>8ull*g[i].len[k])return 1;t+=n;}}
 t+=2ull*(nC-d);if(t>0x1fffffff)return 1;at[nG]=t;X=alloc_(8*t+16);st=alloc_(4*nC+4);nPt=t;st[nC]=t;uint32_t q=0,a=0;for(uint32_t i=0;i<=nG;i++){uint32_t e=i<nG?g[i].c0:nC;if(i<nG)a=at[i]-2*(e-q);else a=t-2*(e-q);for(;q<e;q++,a+=2){st[q]=a;__builtin_memcpy(X+2*a,E+4*q,16);}if(i<nG)q=g[i].c1;}return 0;}
// lines [c0,c1) came back from a helper: their starts, moved to where the points now lie
EX(starts) void starts(const uint32_t*s,uint32_t c0,uint32_t c1,uint32_t add){for(uint32_t c=c0;c<c1;c++)st[c]=s[c-c0]+add;}
// get the memory for the spelled-out outlines ready while the helpers work
EX(warm) void warm(uint32_t n){uint32_t b=mark();volatile uint8_t*p=alloc_(n);for(uint32_t i=0;i<n;i+=4096)p[i]=0;brk_=b;}
EX(job) void job(uint32_t n,int32_t*e,uint8_t*g,int32_t*h){nC=n;E=e;gid=g;ph=h;}
EX(ends) uint32_t ends(uint32_t k){return k==0?(uint32_t)E:k==1?(uint32_t)gid:(uint32_t)ph;}
// ---- which places lie on both sides of each line, and how important the line is ----
// side[2q]: place whose ring runs forward along line q, side[2q+1]: backward, -1: none. rank: 0 between two places of the same unions; u: the topmost union layer that changes here; 15: only one side has a place; +16: lies on the 180 degree cut
static int32_t*side;static uint8_t*rank_;
EX(sides) void sides(void){side=alloc_(8*nC+8);rank_=alloc_(nC+1);memset(side,255,8*nC);for(uint32_t p=0;p<nP;p++){uint32_t a=ls[rs[ps[p]]],z=ls[rs[ps[p+1]]];for(uint32_t j=a;j<z;j++)side[rf[j]]=p;}
 for(uint32_t q=0;q<nC;q++){int32_t a=side[2*q],b=side[2*q+1];int r=0;if(a<0||b<0)r=15;else for(int u=nU-1;u>=0;u--)if(par[u][a]!=par[u][b])r=u+1;const int32_t*e=E+4*q;if(e[0]==e[2]&&(e[0]==180000000||e[0]==-180000000)){r|=16;for(uint32_t i=st[q];i<st[q+1];i++)if(X[2*i]!=e[0]){r&=15;break;}}rank_[q]=r;}}
EX(more) uint32_t more(uint32_t k){return k==0?(uint32_t)side:k==1?(uint32_t)rank_:k==2?(uint32_t)lab:k<6?(uint32_t)par[k-3]:k==6?(uint32_t)area:(uint32_t)pbox;}
// ---- every outline spelled out, the way other formats hand them over ----
static int32_t*OX;static uint32_t*OS;static uint32_t ON;
EX(outlines) uint32_t outlines(void){OS=alloc_(4*nRing+4);uint32_t c=0;for(uint32_t r=0;r<nRing;r++){OS[r]=c;uint32_t a=ls[r],z=ls[r+1];for(uint32_t j=a;j<z;j++){uint32_t q=rf[j]>>1;c+=st[q+1]-st[q];}c-=z-a-1;}OS[nRing]=c;ON=c;OX=alloc_(8*c+32);int32_t*o=OX;
 for(uint32_t r=0;r<nRing;r++)for(uint32_t j=ls[r];j<ls[r+1];j++){uint32_t q=rf[j]>>1,sk=j>ls[r];const int32_t*s=X+2*st[q],*e=X+2*st[q+1];if(rf[j]&1){e-=2*sk;while(e-s>=4){e-=4;wasm_v128_store(o,wasm_i64x2_shuffle(wasm_v128_load(e),wasm_v128_load(e),1,0));o+=4;}if(e>s){o[0]=s[0];o[1]=s[1];o+=2;}}else{s+=2*sk;uint32_t n=e-s;if(n>32)__builtin_memcpy(o,s,4*n);else for(uint32_t i=0;i<n;i+=4)wasm_v128_store(o+i,wasm_v128_load(s+i));o+=n;}}
 return 0;}
EX(outl) uint32_t outl(uint32_t k){return k==0?(uint32_t)OX:k==1?(uint32_t)OS:ON;}

// ---- values over time: one opened block (byte planes, changes or plain, by place or by year) into whole numbers, year by year; blank = the smallest number. 1 = damaged
EX(vals) uint32_t vals(const uint8_t*r,uint32_t len,uint32_t m,uint32_t T,int32_t*o){uint32_t N=m*T,W=r[0]&15,way=r[0]>>4,hole=r[1],hz=hole?(N+7)>>3:0;if(W>4||way>3||2+hz+(uint64_t)W*N!=len)return 1;const uint8_t*b=r+2,*p=b+hz;uint32_t*a=alloc_(4*N+32);if(W==0)memset(a,0,4*N);else if(W==1){uint32_t i=0;for(;i+16<=N;i+=16){v128_t v=wasm_v128_load(p+i),l=wasm_u16x8_extend_low_u8x16(v),h=wasm_u16x8_extend_high_u8x16(v);wasm_v128_store(a+i,wasm_u32x4_extend_low_u16x8(l));wasm_v128_store(a+i+4,wasm_u32x4_extend_high_u16x8(l));wasm_v128_store(a+i+8,wasm_u32x4_extend_low_u16x8(h));wasm_v128_store(a+i+12,wasm_u32x4_extend_high_u16x8(h));}for(;i<N;i++)a[i]=p[i];}else if(W==2){for(uint32_t i=0;i<N;i++)a[i]=p[i]|p[N+i]<<8;}else if(W==3){for(uint32_t i=0;i<N;i++)a[i]=p[i]|p[N+i]<<8|p[2*N+i]<<16;}else for(uint32_t i=0;i<N;i++)a[i]=p[i]|p[N+i]<<8|p[2*N+i]<<16|(uint32_t)p[3*N+i]<<24;
 if(way==0){for(uint32_t i=0;i<m;i++)o[i]=uz(a[i]);for(uint32_t i=m;i<N;i++)o[i]=(int32_t)((uint32_t)o[i-m]+(uint32_t)uz(a[i]));}else if(way==2)__builtin_memcpy(o,a,4*N);else if(way==1){uint32_t*q=a;for(uint32_t i=0;i<m;i++){uint32_t s=0;for(uint32_t t=0,at=i;t<T;t++,at+=m){s+=(uint32_t)uz(*q++);o[at]=s;}}}else{uint32_t*q=a;for(uint32_t i=0;i<m;i++)for(uint32_t t=0,at=i;t<T;t++,at+=m)o[at]=*q++;}
 if(hole)for(uint32_t i=0;i<N;i++)if(b[i>>3]>>(i&7)&1)o[i]=INT32_MIN;return 0;}

static inline uint64_t vl(const uint8_t**p){uint64_t v=0;int s=0;for(;;){uint64_t b=*(*p)++;v|=(b&127)<<s;if(b<128||s>56)return v;s+=7;}}
// one run of codes, growing, each as the step from the one before. 1 = damaged
EX(codes) uint32_t codes_(const uint8_t*p,uint32_t len,uint32_t m,double first,double*o){const uint8_t*e=p+len;uint64_t q=(uint64_t)first;for(uint32_t i=0;i<m;i++){if(p>=e)return 1;q+=vl(&p);o[i]=(double)q;}return p!=e;}
// one run of places (numbers below n), each as the step from the one before. 1 = damaged
EX(places) uint32_t places_(const uint8_t*p,uint32_t len,uint32_t m,uint32_t n,uint32_t*o){const uint8_t*e=p+len;int64_t r=0;for(uint32_t i=0;i<m;i++){if(p>=e)return 1;r+=uz(vr(&p));if(r<0||r>=n)return 1;o[i]=r;}return p!=e;}
// the other way round: one block of values (m places x T times, NaN = blank) laid out in the four ways a years file knows. Gives 0, or 1 when a value is not a whole number after times k (then lay it out with k = 0: every bit of the number is kept)
EX(lay) uint32_t lay(const double*v,uint32_t m,uint32_t T,double k,uint8_t*o,uint32_t*len){uint32_t N=m*T,hz=(N+7)>>3,at=brk_;uint8_t*H=alloc_(hz+8);memset(H,0,hz);uint32_t hole=0;int64_t*a=alloc_(8*N+16),*b=alloc_(8*N+16),*last=alloc_(8*m+16);int64_t lo=INT64_MAX,hi=0;len[0]=len[1]=len[2]=len[3]=0;
 for(uint32_t i=0;i<N;i++){double x=v[i];if(x!=x){hole=1;H[i>>3]|=1<<(i&7);a[i]=0;continue;}if(k==0){__builtin_memcpy(a+i,v+i,8);continue;}double y=__builtin_floor(x*k+.5);if(!(y>-9007199254740992.0&&y<9007199254740992.0)||y/k!=x){brk_=at;return 1;}int64_t q=(int64_t)y;a[i]=q;if(q<lo)lo=q;}
 for(uint32_t way=0;way<4;way++){if(k==0&&way>1)break;if((way&2)&&lo<0)continue;memset(last,0,8*m);uint64_t mx=0;for(uint32_t t=0;t<T;t++)for(uint32_t i=0;i<m;i++){uint32_t p=t*m+i,to=way&1?i*T+t:p;if(hole&&(H[p>>3]>>(p&7)&1)){b[to]=0;continue;}int64_t q=a[p];if(k!=0&&!(way&2)){int64_t d=q-last[i];last[i]=q;q=d<0?-2*d-1:2*d;}b[to]=q;mx|=q;}
  uint32_t W=0;if(k==0)W=8;else while(W<8&&mx>>(8*W))W++;uint8_t*c=o;c[0]=W|(k==0?way|4:way)<<4;c[1]=hole;c+=2;if(hole){__builtin_memcpy(c,H,hz);c+=hz;}for(uint32_t j=0;j<W;j++,c+=N){uint32_t s=8*j;for(uint32_t i=0;i<N;i++)c[i]=(uint64_t)b[i]>>s;}len[way]=c-o;o+=(len[way]+7)&~7u;}
 brk_=at;return 0;}
// ---- packing helpers. A column at one time is n doubles at v; blank = NaN or equal to bl
// o: blanks, smallest, largest, sum of the whole numbers (value times k). 0 = every value is whole after times k, 1 = not, 2 = endless
EX(look) uint32_t look_(const double*v,uint32_t n,double bl,double k,double*o){uint32_t e=0;double a=__builtin_inf(),b=-a,s=0;for(uint32_t i=0;i<n;i++){double x=v[i];if(x!=x||x==bl){e++;continue;}if(x-x!=0)return 2;if(x<a)a=x;if(x>b)b=x;if(k!=0){double y=__builtin_floor(x*k+.5);if(y/k!=x||y>=9007199254740992.0||y<=-9007199254740992.0)return 1;s+=y;}else s+=x;}o[0]=e;o[1]=a;o[2]=b;o[3]=s;return 0;}
// counts how often each whole number (value times k, less lo) comes up; gives how many are above zero
EX(tally) uint32_t tally_(const double*v,uint32_t n,double bl,double k,double lo,uint32_t*h){uint32_t up=0;for(uint32_t i=0;i<n;i++){double x=v[i];if(x!=x||x==bl)continue;h[(uint32_t)(__builtin_floor(x*k+.5)-lo)]++;up+=x>0;}return up;}
// one run of m places at one time, picked in map order: header, blank marks, byte planes (way 2 plain, way 0 when there are minus values). Gives the length, 0 = not whole
EX(plain) uint32_t plain_(const double*v,const uint32_t*ord,uint32_t m,double bl,double k,uint8_t*o){uint32_t at=brk_,hz=(m+7)>>3,hole=0,ok=1;uint8_t*H=alloc_(hz+8);memset(H,0,hz);uint32_t*a=alloc_(4*m+32);int64_t mx=0,mn=0;for(uint32_t i=0;i<m;i++){double x=v[ord[i]];if(x!=x||x==bl){hole=1;H[i>>3]|=1<<(i&7);a[i]=0;continue;}double y=k==1?x:__builtin_floor(x*k+.5);int64_t q=(int64_t)y;if(q>mx)mx=q;if(q<mn)mn=q;a[i]=(uint32_t)q;}
 if(mx>=(1ll<<31)-1||mn<=-(1ll<<30)){brk_=at;return 0;}uint32_t way=2;if(mn<0){way=0;mx=0;for(uint32_t i=0;i<m;i++){int32_t q=(int32_t)a[i];uint32_t u=((uint32_t)q<<1)^(uint32_t)(q>>31);if(hole&&(H[i>>3]>>(i&7)&1))u=0;a[i]=u;if(u>mx)mx=u;}}
 uint32_t W=0;while(W<4&&(uint64_t)mx>>(8*W))W++;uint8_t*c=o;c[0]=W|way<<4;c[1]=hole;c+=2;if(hole){__builtin_memcpy(c,H,hz);c+=hz;}for(uint32_t j=0;j<W;j++,c+=m){uint32_t s=8*j;for(uint32_t i=0;i<m;i++)c[i]=a[i]>>s;}brk_=at;return c-o;}

// ---- point layers ----
static Set DL[2],DT;EX(slot) void slot(uint32_t k){DL[k&1]=DT;}EX(dtab) int dtab(const uint8_t*p,uint32_t len,int32_t C){uint32_t nk=C<0?KLINK:KDOT(C);if(len<nk||(len-nk)%256)return 1;uint32_t nT=(len-nk)/256;for(uint32_t i=0;i<nk;i++)if(p[i]>=nT)return 2;uint32_t*T=alloc_((nT<<(PB+2))+8);const uint8_t*f=p+nk;for(uint32_t t=0;t<nT;t++){uint32_t at=0;for(uint32_t s=0;s<128;s++,f+=2){uint32_t q=f[0]|f[1]<<8;if(at+q>(1u<<PB))return 3;uint32_t v=s|q<<8;for(uint32_t i=0;i<q;i++)T[(t<<PB)+at++]=v|i<<20;}if(at!=(1u<<PB))return 4;}DT.map=p;DT.tab=T;return 0;}
EX(dots) uint32_t dots_(const DB*B,const int32_t*S,const double*Q,const uint8_t*p,uint32_t len,uint32_t*row,double*code,int32_t*xy,int32_t*cols,uint8_t*hole,uint8_t*pj){if(len<4)return 1;CO c;start(&c,&DT,p,len);return dots(&c,B,S,Q,row,code,xy,cols,hole,pj,(uint8_t*)alloc_(B->n));}
EX(links) uint32_t links_(uint32_t k,const uint8_t*p,uint32_t len,uint32_t n,uint32_t r0,uint32_t N,const uint8_t*pop,const uint32_t*tot,uint32_t*st,uint32_t*to,uint32_t*much,uint32_t cap){if(len<4)return 9;CO c;start(&c,&DL[k&1],p,len);return links(&c,n,r0,N,pop,tot,st,to,much,cap);}
EX(popc) void popc(uint32_t n,const uint32_t*v,uint8_t*o){for(uint32_t i=0;i<n;i++)o[i]=MN(cl_(v[i]),23);}
