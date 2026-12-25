// Tight packing for map files: one shared set of code tables for the whole file, and every number coded knowing what is around it.
// The same walk through the data writes and reads (CODER decides), so both sides always agree. Copyright (c) 2026 LFC Foundry. MIT License.
// The entropy coder is range ANS (Jarek Duda, arXiv:1311.2540; byte-wise form after Fabian Giesen's public domain ryg_rans).
#ifndef PB
#define PB 10
#endif
#define NSYM 128
typedef struct{uint16_t f,c;uint8_t s,q,w,z;}Slot; // reading: frequency, offset in it; symbol
typedef struct{const uint8_t*map;const uint32_t*tab;}Set; // map: situation -> table; tab: 2048 entries each: sym | freq<<8 | bias<<20
#ifndef PACKER
typedef struct{uint32_t x;const uint8_t*p,*end;uint64_t bit;const Set*t;uint32_t left;}CO;
static inline uint32_t sy(CO*c,uint32_t k,uint32_t s){(void)s;uint32_t x=c->x,e=c->t->tab[(uint32_t)c->t->map[k]<<PB|(x&((1<<PB)-1))];x=((e>>8&0xfff)+0)*(x>>PB)+(e>>20);if(x<65536){uint16_t w;__builtin_memcpy(&w,c->p,2);x=x<<16|w;c->p+=2;}c->x=x;return e&255;}
static inline uint32_t rb(CO*c,uint32_t n,uint32_t v){(void)v;uint64_t w;__builtin_memcpy(&w,c->end-8-(c->bit>>3),8);w=w<<(c->bit&7)>>1>>(63-n);c->bit+=n;return(uint32_t)w;}
static void start(CO*c,const Set*t,const uint8_t*p,uint32_t len){__builtin_memcpy(&c->x,p,4);c->p=p+4;c->end=p+len;c->bit=0;c->t=t;}
#define WR 0
#else
#define WR 1
typedef struct{uint32_t*h;uint32_t*ops;uint32_t n,cap;const uint8_t*map;const uint16_t*fr,*cu;int count;double raw;}CO;
static void op(CO*c,uint32_t v){if(c->n==c->cap)__builtin_trap();c->ops[c->n++]=v;}
static inline uint32_t sy(CO*c,uint32_t k,uint32_t s){if(s>=NSYM)__builtin_trap();if(c->count){c->h[k*NSYM+s]++;}else op(c,(uint32_t)c->map[k]<<8|s);return s;}
static inline uint32_t rb(CO*c,uint32_t n,uint32_t v){if(!n)return 0;if(c->count)c->raw+=n;else{while(n>16){n-=16;op(c,1u<<31|15<<16|(v>>n&0xffff));}op(c,1u<<31|(n-1)<<16|(v&((1u<<n)-1)));}return v;}
#endif
// the points that come out are summed up as well: each point counts, so one moved point always changes the sum. 16 bits of it go into the end state, which costs no bytes
#define MIX 0x9E3779B97F4A7C15ull
static inline uint64_t sum_(uint64_t h,const int32_t*O,uint32_t n){for(uint32_t i=0;i<n;i++){uint64_t v;__builtin_memcpy(&v,O+2*i,8);h=(h+v)*MIX;}return h;}
static inline uint32_t sum16(uint64_t h){h^=h>>32;h*=MIX;return(uint32_t)(h>>48);}
static inline uint32_t b32(uint32_t v){return v?32-__builtin_clz(v):0;}
// plain number: size class (two per doubling) coded, the rest of its bits as they are
static inline uint32_t un(CO*c,uint32_t k,uint32_t v){uint32_t s=0,n=0;if(WR){if(v<4)s=v;else{n=b32(v)-2;s=(n<<1)+(v>>n);}}s=sy(c,k,s);if(s<4)return s;n=(s>>1)-1;return(2|(s&1))<<n|rb(c,n,v&((1u<<n)-1));}
// number with a sign
static inline int32_t sn(CO*c,uint32_t k,int32_t v,uint32_t*cl){uint32_t s=0,n=0,a=v<0?-(uint32_t)v:v;if(WR){if(a<4)s=a;else{n=b32(a)-2;s=(n<<1)+(a>>n);}s=s?2*s-(v<0):0;}s=sy(c,k,s);*cl=s;uint32_t m=(s+1)>>1;if(m<4)a=m;else{n=(m>>1)-1;a=(2|(m&1))<<n|rb(c,n,a&((1u<<n)-1));}return s&1?-(int32_t)a:(int32_t)a;}
static inline int32_t sg(CO*c,uint32_t k,int32_t v){uint32_t q;return sn(c,k,v,&q);}
// doubling class of a positive number, two per doubling when given a square
static inline int32_t ex2(double v){uint64_t u;__builtin_memcpy(&u,&v,8);int32_t e=(int32_t)(u>>52)-1022;return e<0?0:e;}
// four per doubling
static inline int32_t ex4(double v){uint64_t u;__builtin_memcpy(&u,&v,8);int32_t e=(int32_t)(u>>51)-2045;return e<0?0:e;}
static double cosd_(int32_t y){double a=(y<0?-(double)y:y)*1e-6*0.017453292519943295,q=a*a;double r=1-q*(1/2.-q*(1/24.-q*(1/720.-q*(1/40320.-q/3628800.))));return r<.02?.02:r;}
#define MN(a,b) ((a)<(b)?(a):(b))
#define MX(a,b) ((a)>(b)?(a):(b))
// ---- fine outlines ----
#define KG0 0
#define KGN (2*10*48*3*9)
#define KW0 KGN
#define KWN (2*10*48*3*25)
#define KU0 (KW0+KWN)
#define KUN (2*96*4*64)
#define KDET (KU0+KUN)
// how sharply does the way turn from (ax,ay) to (bx,by): 0 straight .. 4 sharp, and the side
static inline int trn(double ax,double ay,double bx,double by){double c=ax*by-ay*bx,d=ax*bx+ay*by,a=c<0?-c:c;int q=(a>.06*d)+(a>.2027*d)+(a>.483*d)+(a>1.26*d);return c<0?-q:q;}
static const uint8_t T3[9]={2,2,1,0,0,0,1,2,2},T5[9]={0,0,1,1,2,3,3,4,4};
// one line at one step: known points I[0..left], new ones go between. O gets all of them. Returns how many steps the line has afterwards. In the packer N holds the new points and R how many go in each gap
static inline uint32_t stepline(CO*c,uint32_t L,uint32_t gd,double K,const int32_t*I,uint32_t left,int32_t*O
#if WR
 ,const int32_t*N,const uint32_t*R
#endif
){double iK=1/K;int32_t*O0=O;O[0]=I[0];O[1]=I[1];O+=2;uint32_t pr=0;uint32_t base=(gd*10+L)*48;double px=0,py=0;int hv=0;
 for(uint32_t g=0;g<left;g++){int32_t cx=I[2*g],cy=I[2*g+1],ex=I[2*g+2],ey=I[2*g+3];double hx=(double)(ex-cx)*K,hy=ey-cy;int nx=g+1<left;double qx=0,qy=0;if(nx){qx=(double)(I[2*g+4]-ex)*K;qy=I[2*g+5]-ey;}
  int d=MN(ex2(hx*hx+hy*hy),47);int ta=hv?trn(px,py,hx,hy):0,tb=nx?trn(hx,hy,qx,qy):0;
  uint32_t run=0,k=KG0+((base+d)*3+pr)*9+(hv?T3[ta+4]:2)*3+(nx?T3[tb+4]:2);
#if WR
  run=R[g];
#endif
  {uint32_t s=run<40?run:0,n=0;if(WR&&run>=40){n=b32(run-39);s=39+n;}s=sy(c,k,s);if(s<40)run=s;else{n=s-39;run=39+((1u<<(n-1))|rb(c,n-1,(run-39)&((1u<<(n-1))-1)));}}
#if !WR
  if(run>c->left)run=c->left;c->left-=run; // a damaged part can never write past its room
#endif
  pr=MN(run,2);
  for(uint32_t m=run+1;m>1;m--){int M=MN(m-2,2);double D=__builtin_sqrt(hx*hx+hy*hy),iD=D>0?1/D:0,cs=hx*iD,s_=hy*iD;int hf=cs<0;if(hf){cs=-cs;s_=-s_;}double t2=s_/(1+cs)*iK,sK=s_*K;double along=__builtin_floor(D*iK/m+.5);
   uint32_t kk=(base+d)*3+M,cw,cu;int32_t x=0,y=0,u=0,w=0;
#if WR
   x=N[0]-cx;y=N[1]-cy;if(hf){x=-x;y=-y;}x+=(int32_t)__builtin_floor(t2*y+.5);y-=(int32_t)__builtin_floor(sK*x+.5);x+=(int32_t)__builtin_floor(t2*y+.5);u=x-(int32_t)along;w=y;
#endif
   w=sn(c,KW0+kk*25+T5[ta+4]*5+T5[tb+4],w,&cw);u=sn(c,KU0+((gd*96+MN(ex4(hx*hx+hy*hy),95))*4+MN(m-2,3))*64+MN((cw+1)>>1,63),u,&cu);
   x=u+(int32_t)along;y=w;x-=(int32_t)__builtin_floor(t2*y+.5);y+=(int32_t)__builtin_floor(sK*x+.5);x-=(int32_t)__builtin_floor(t2*y+.5);if(hf){x=-x;y=-y;}
#if WR
   if(x!=N[0]-cx||y!=N[1]-cy)__builtin_trap();N+=2;
#endif
   px=(double)x*K;py=y;hv=1;cx+=x;cy+=y;O[0]=cx;O[1]=cy;O+=2;
   if(m>2||1){hx=(double)(ex-cx)*K;hy=ey-cy;d=MN(ex2(hx*hx+hy*hy),47);ta=trn(px,py,hx,hy);tb=nx?trn(hx,hy,qx,qy):0;}}
  px=hx;py=hy;hv=1;O[0]=ex;O[1]=ey;O+=2;}
 return(O-O0)/2-1;}
