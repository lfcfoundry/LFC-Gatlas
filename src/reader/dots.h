// Point layers, tight: places in runs of codes that go up, then their numbers, then where they are. Same walk for writing and reading. Copyright (c) 2026 LFC Foundry. MIT License.
// spec: [columns, kind of place (0 steps from the last one, 1 inside a hexagon), column that helps the place or -1, projections] then 4 numbers a column: kind (0 part of a whole, 1 beside another column, 2 steps), column a, turned round, columns taken off it as bits
#define DR0 0
#define DS0 64
#define DX0 (DS0+64)
#define DXN (61*6)
#define DY0 (DX0+DXN)
#define DYN (61*6*48)
#define DC0 (DY0+DYN)
#define DCN (41*10*24)
#define KDOT(C) (DC0+(C)*DCN)
static inline uint32_t cl_(uint32_t v){if(v<4)return v;uint32_t n=b32(v)-2;return(n<<1)+(v>>n);}
static inline double atn(double t){ /* arc tangent, 0..1 */double b=0;if(t>.4142135623730950){t=(t-1)/(t+1);b=.7853981633974483;}double q=t*t;return b+t*(1-q*(1/3.-q*(1/5.-q*(1/7.-q*(1/9.-q*(1/11.-q*(1/13.-q*(1/15.-q*(1/17.-q*(1/19.-q*(1/21.-q*(1/23.-q/25.))))))))))));}
static double at2(double y,double x){double a=y<0?-y:y,b=x<0?-x:x,r=a>b?1.5707963267948966-atn(b/a):b>0?atn(a/b):0;if(x<0)r=3.141592653589793-r;return y<0?-r:r;}
typedef struct{uint32_t n,row0;double x0,y0,step;double M1,M2;int32_t bx,by;uint32_t size,res;}DB; // block: places, first row (kind 1), grid; M1 codes in a run, M2 run numbers in a group; box corner in steps; size of the hexagons and the finest one
// middle of a hexagon in millionths of a degree. q: 9 numbers of its projection
// l: what was worked out for the last one: its code without the last two steps, and the lattice place that far
typedef struct{uint64_t c;double i,j;}Last;
#define HEX1(r,d) {double a_,b_;if((r)&1){a_=2*i+j;b_=3*j-i;}else{a_=3*i-j;b_=i+2*j;}i=a_+HI_[d];j=b_+HJ_[d];}
static const double HI_[8]={0,-1,0,-1,1,0,1,0},HJ_[8]={0,-1,1,0,0,-1,1,0};
static void hexmid(double code,uint32_t size,uint32_t res,const double*q,double*o,Last*l){uint64_t c=(uint64_t)code,f=c>>6;double i=0,j=0;uint32_t r=1;if(size>2){if(l->c!=f+1){for(;r+2<=size;r++)HEX1(r,(uint32_t)(c>>(3*(size-r)))&7);l->c=f+1;l->i=i;l->j=j;}else{i=l->i;j=l->j;}r=size-1;}for(;r<=res;r++)HEX1(r,r<=size?(uint32_t)(c>>(3*(size-r)))&7:0);
 double X=q[0]+q[1]*i+q[2]*j,Y=q[3]+q[4]*i+q[5]*j,Z=q[6]+q[7]*i+q[8]*j;o[0]=at2(Y,X)*57295779.51308232;o[1]=at2(Z,__builtin_sqrt(X*X+Y*Y))*57295779.51308232;}
static inline int32_t rnd(double v){return(int32_t)__builtin_floor(v+.5);}
// row, code, xy (steps), cols one after another, hole: 1 = blank, pj: projection of each. The packer reads them, the reader fills them
static uint32_t dots(CO*c,const DB*B,const int32_t*S,const double*Q,uint32_t*row,double*code,int32_t*xy,int32_t*cols,uint8_t*hole,uint8_t*pj,uint8_t*tmp){
 const uint32_t n=B->n,C=S[0],hx=S[1];const int32_t*s=S+4;
 {uint32_t ps=0,cl;double run=0,at=0;uint32_t rw=0;int64_t A=0,D=0;const int64_t M2=(int64_t)B->M2;
  for(uint32_t i=0;i<n;i++){uint32_t st=0;
#if WR
   if(i&&row[i]==rw+1){double d=code[i]-code[i-1];if(__builtin_floor(code[i]/B->M1)==run&&d>0&&d<2147483648.)st=(uint32_t)d;}
#endif
   if(i)st=un(c,DR0+MN(ps,60),st);ps=cl_(st);
   if(!st){int64_t a=0,d=0;int32_t r=0;uint32_t b=0;
#if WR
    {run=__builtin_floor(code[i]/B->M1);int64_t k=(int64_t)run;a=k/M2-A;d=k%M2-D;b=(uint32_t)(code[i]-run*B->M1);r=(int32_t)(row[i]-rw);}
#endif
    a=sn(c,DS0,(int32_t)a,&cl);d=sn(c,DS0+1+(a!=0),(int32_t)d,&cl);A+=a;D+=d;b=un(c,DS0+3,b);r=hx?0:sn(c,DS0+4,r,&cl);run=(double)(A*M2+D);at=run*B->M1+b;rw+=r;if(hx&&!i)rw=B->row0;else if(hx)rw++;}
   else{at+=st;rw++;}
#if WR
   if(at!=code[i]||rw!=row[i])return 2;
#endif
   code[i]=at;row[i]=rw;tmp[i]=st==0?0:st==1?1:st<4?2:st<100?3:4;if(tmp[i]&&i&&__builtin_floor(code[i]/1000)!=__builtin_floor(code[i-1]/1000))tmp[i]=5;}}
 // the numbers
 uint32_t hm=0;
#if WR
 for(uint32_t k=0;k<C;k++)for(uint32_t i=0;i<n;i++)if(hole[k*n+i]){hm|=1u<<k;break;}
#endif
 hm=un(c,DS0+5,hm);
 for(uint32_t k=0;k<C;k++){int32_t*v=cols+k*n;uint8_t*h=hole+k*n;const int32_t*p=s+4*k;const uint32_t K=DC0+k*DCN;if(hm>>k&1){uint32_t b=0;for(uint32_t i=0;i<n;i++)h[i]=b=sy(c,DS0+6+b,h[i]);}
#if !WR
  else for(uint32_t i=0;i<n;i++)h[i]=0;
#endif
  uint32_t cu;if(p[0]==2){int32_t l=0;for(uint32_t i=0;i<n;i++){if(h[i]){v[i]=0;continue;}l=(int32_t)((uint32_t)l+(uint32_t)sn(c,K+MN(B->size,40),(int32_t)((uint32_t)v[i]-(uint32_t)l),&cu));v[i]=l;}continue;}
  if(p[0]==1){const int32_t*a=p[1]<0?0:cols+p[1]*n;uint32_t q1=0,q2=0;for(uint32_t i=0;i<n;i++){if(h[i]){v[i]=0;continue;}if(WR&&v[i]<0)return 3;uint32_t q=MN(cl_((q1+q2+1)>>1),39);v[i]=(int32_t)un(c,K+(a?MN(cl_(a[i]),40)*240:0)+q,(uint32_t)v[i]);q2=q1;q1=v[i];}continue;}
  const int32_t*a=cols+p[1]*n;const uint32_t off=(uint32_t)p[3]&0xffff,of2=(uint32_t)p[3]>>16;uint32_t v1=0,v2=0,t1=0,t2=0;const int32_t*O[16],*O2[16];uint32_t no=0,n2=0;for(uint32_t j=0;j<k;j++){if(off>>j&1&&no<16)O[no++]=cols+j*n;if(of2>>j&1&&n2<16)O2[n2++]=cols+j*n;}
  for(uint32_t i=0;i<n;i++){if(h[i]){v[i]=0;continue;}int32_t r=a[i],r2=0;for(uint32_t j=0;j<no;j++)r-=O[j][i];if(r<0)r=0;if(n2){r2=a[i];for(uint32_t j=0;j<n2;j++)r2-=O2[j][i];if(r2<0)r2=0;}
   uint32_t T=t1+t2,rt=9;if(T){uint32_t q=v1+v2;rt=q>=T?8:(uint32_t)(8.*q/T);}uint32_t x=0;
#if WR
   if(v[i]<0||(p[2]&&v[i]>r))return 4;x=p[2]?r-v[i]:v[i];
#endif
   x=un(c,K+(MN(cl_(r),40)*10+rt)*24+(n2?MN(cl_(r2),23):0),x);v2=v1;t2=t1;v1=x;t1=a[i];v[i]=p[2]?r-(int32_t)x:(int32_t)x;}}
 // where they are
 uint32_t cx=0;if(hx){Last la={0,0,0};uint32_t b=0;const int32_t*a=S[2]<0?0:cols+S[2]*n;for(uint32_t i=0;i<n;i++){b=pj[i]=sy(c,DS0+16+MN(b,40),pj[i]);if(b>=(uint32_t)S[3])return 5;double m[2];hexmid(code[i],B->size,B->res,Q+9*b,m,&la);if(m[0]<B->x0-1)m[0]+=360e6;int32_t X=rnd((m[0]-B->x0)/B->step),Y=rnd((m[1]-B->y0)/B->step);uint32_t k=MN(B->size,15)*16+(a?MN((uint32_t)a[i],15):0);
   int32_t u=sn(c,DX0+k,xy[2*i]-X,&cx),w=0;w=sn(c,DY0+k*48+MN(cx,47),xy[2*i+1]-Y,&cx);xy[2*i]=X+u;xy[2*i+1]=Y+w;}return 0;}
 int32_t X=B->bx,Y=B->by;uint32_t p1=0,p2=0,p3=0,cy;for(uint32_t i=0;i<n;i++){uint32_t k=MN((2*p1+p2+p3+1)>>1,60)*6+tmp[i];if(!i)k=DXN-1;int32_t u=sn(c,DX0+k,xy[2*i]-X,&cx),w=sn(c,DY0+k*48+MN(cx,47),xy[2*i+1]-Y,&cy);X+=u;Y+=w;xy[2*i]=X;xy[2*i+1]=Y;p3=p2;p2=p1;p1=MX((cx+1)>>1,(cy+1)>>1);if(!i)p1=0;}
 return 0;}
