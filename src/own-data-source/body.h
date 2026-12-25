#define BTAIL 0
static int memcmp_(const uint8_t*a,const char*b,int n){for(int i=0;i<n;i++)if(a[i]!=(uint8_t)b[i])return 1;return 0;}
static inline uint32_t bnum(const uint8_t*r,uint64_t*bit,uint32_t w){if(w<2)return w;uint64_t v;__builtin_memcpy(&v,r+(*bit>>3),8);v>>=*bit&7;*bit+=w-1;return(uint32_t)(v&((1ull<<(w-1))-1))|(1u<<(w-1));}
static inline void bputs(uint8_t*r,uint64_t*bit,uint32_t v,uint32_t w){if(w<2)return;uint64_t q=(uint64_t)(v&((1u<<(w-1))-1))<<(*bit&7);uint64_t o;__builtin_memcpy(&o,r+(*bit>>3),8);o|=q;__builtin_memcpy(r+(*bit>>3),&o,8);*bit+=w-1;}
#define ADD(e_,li_,bw_) do{const int32_t*c_=(e_);if(first){first=0;fx0=c_[(bw_)?2:0];fy0=c_[(bw_)?3:1];}for(int t_=0;t_<4;t_+=2){a0=MN(a0,c_[t_]);a2=MX(a2,c_[t_]);a1=MN(a1,c_[t_+1]);a3=MX(a3,c_[t_+1]);}}while(0)
// a known line: how far back it was used, and (the rare case) not turned around
static inline uint32_t RS(uint32_t t){uint32_t d=t>>1;return 2+2*(d<40?d:39+b32(d-39))+(~t&1);}
// ---- one block of places: borders, corners, label records, names, group list. The walk reads (or gives back) the plain layout of 32 sections, byte for byte ----
typedef struct{uint32_t p,own,loc,polys,ng,NL;int32_t bx[4];}BI;
static inline uint32_t rvr(const uint8_t**p){uint32_t v=0;int s=0;for(;;){uint32_t b=*(*p)++;v|=(b&127)<<s;if(b<128||s>28)return v;s+=7;}}
static inline void wvr(uint8_t**p,uint32_t v){while(v>127){*(*p)++=v&127|128;v>>=7;}*(*p)++=v;}
static inline uint32_t ZZ(int32_t v){return((uint32_t)v<<1)^(uint32_t)(v>>31);}
static inline int32_t UZ(uint32_t v){return(int32_t)(v>>1)^-(int32_t)(v&1);}
static double lnd(double v){uint64_t u;__builtin_memcpy(&u,&v,8);int e=(int)(u>>52)-1023;u=(u&0xfffffffffffffull)|1023ull<<52;double m;__builtin_memcpy(&m,&u,8);if(m>1.4142135623730951){m*=.5;e++;}double t=(m-1)/(m+1),q=t*t;return e*0.6931471805599453+2*t*(1+q*(1/3.+q*(1/5.+q*(1/7.+q*(1/9.+q/11.)))));}
enum{B_FLAG=0,B_GS=8,B_PH=B_GS+256,B_KIN=B_PH+4,B_ROW=B_KIN+12,B_NAME=B_ROW+40,B_POLY=B_NAME+80,B_REF=B_POLY+16,B_BW=B_REF+224,B_EXT=B_BW+16,B_NODE=B_EXT+16,B_X=B_NODE+64,B_Y=B_X+2*4*32,B_BOX=B_Y+2*64*32,B_ROOM=B_BOX+2*24*16,B_SPOT=B_ROOM+32,B_AREA=B_SPOT+64,B_GRP=B_AREA+1024,B_SEG=B_GRP+16,KBODY=B_SEG+12*20};
static inline int32_t clampi(int32_t v,int32_t a,int32_t b){return v<a?a:v>b?b:v;}
// gives 0 when done, else what went wrong. raw: the plain layout (read when packing, written when opening, cap bytes at most)
static uint32_t body(CO*c,const BI*B,const double*steps,uint8_t*raw,uint32_t cap){const uint8_t*r[32];uint8_t*w[32],*w0[32];uint32_t mk=brk_,n=B->p;
 if(WR){const uint8_t*q=raw+128;for(int i=0;i<32;i++){r[i]=q;q+=((uint32_t*)raw)[i];}}else{/* room for each section: generous, small blocks */for(int i=0;i<32;i++){uint32_t z=i<3||i==26||i>28?5*n+5*B->polys:i==27?cap:i==28?26*n:i==9?B->own:i==10?10*B->own:i>=12&&i<26?5*B->ng:cap;w[i]=w0[i]=alloc_(z+16);}}
#define GV(k) (WR?rvr(&r[k]):0u)
#define PV(k,v) do{if(!WR)wvr(&w[k],v);}while(0)
 const uint32_t*H=(const uint32_t*)raw;uint32_t hg=sy(c,B_FLAG,WR?H[9]>0:0),nU=0,nm=1;if(WR)for(int u=0;u<3;u++)if(H[29+u])nU=u+1;nU=sy(c,B_FLAG+1,nU);
 if(WR){const uint8_t*q=r[27];for(uint32_t i=0;i<n&&nm;i++){if(r[26][i]!=11||memcmp_(q,"Block ",6))nm=0;for(int j=6;j<10&&nm;j++)if(q[j]<48||q[j]>57)nm=0;q+=10;}if(!H[28]&&n)return 1;}nm=sy(c,B_FLAG+2,nm);
 uint8_t*G=alloc_(B->own+1);int32_t*PH=alloc_(8*B->own+8);if(!WR&&B->own>cap)return 2;{uint32_t l=0;for(uint32_t i=0;i<B->own;i++){uint32_t g=0;if(hg){g=WR?r[9][i]:0;uint32_t hi=sy(c,B_GS+(l>>4),g>>4),lo=sy(c,B_GS+16+hi*16+(l&15),g&15);g=hi<<4|lo;if(!WR)*w[9]++=g;l=g;}G[i]=g;PH[2*i]=PH[2*i+1]=0;if(g)for(int j=0;j<2;j++){uint32_t v=GV(10);v=un(c,B_PH+j,v);PV(10,v);PH[2*i+j]=UZ(v);}}}
 int32_t*E=alloc_(16*B->loc+16),*N=alloc_(16*B->loc+16);uint32_t*rf=alloc_(4*4096);uint32_t nl=0,no=0,nn=0;int32_t row=0,kin[3]={0,0,0},lx=0,kx=0,ky=0;uint64_t bitr=0;uint8_t*bwz=WR?0:w0[8];uint64_t bitw=0;if(!WR)memset(bwz,0,cap+16);
 struct{int32_t k,row,off;}ca[32];uint32_t nca=0;double W=B->bx[2]-B->bx[0],Hh=B->bx[3]-B->bx[1];double K=cosd_(B->bx[1]/2+B->bx[3]/2);uint32_t kp=~0u;int32_t W1=MX(1,B->bx[2]-B->bx[0]),H1=MX(1,B->bx[3]-B->bx[1]);
 double iW=255/MX(W,1),iH=255/MX(Hh,1);uint32_t sW=MN(ex2(W*W/65025.)/2,15),sH=MN(ex2(Hh*Hh/65025.)/2,15);uint8_t*Lz=0;const uint8_t*lq=0,*lxq=0,*lyq=0;if(WR&&n){lq=r[28];Lz=(uint8_t*)lq+H[28]-6*n;lxq=lq+2*n;lyq=lxq;for(uint32_t i=0;i<n;i++)rvr(&lyq);}else Lz=alloc_(6*n+1);uint8_t*er=alloc_(2*n+1),*xs=alloc_(5*n+8),*xw=xs,*ys=alloc_(5*n+8),*yw=ys;
 for(uint32_t i=0;i<n;i++){
  // which larger places, which row, which name
  uint32_t kv[3]={0,0,0},ms=0;for(uint32_t u=0;u<nU;u++){kv[u]=GV(29+u);ms|=(kv[u]!=0)<<u;}ms=sy(c,B_KIN+6+(kp!=0),ms);kp=ms;for(uint32_t u=0;u<nU;u++){if(ms>>u&1)kv[u]=un(c,B_KIN+u,kv[u]-1)+1;PV(29+u,kv[u]);kin[u]+=UZ(kv[u]);}
  int32_t k=nU?kin[nU-1]:0;uint32_t a=0;while(a<nca&&ca[a].k!=k)a++;int32_t v=WR?UZ(GV(0)):0;int32_t to=row+v,p0=a<nca?ca[a].row:row;v=sg(c,B_ROW+(a<nca?1+MN(a,2):0),to-p0-1);to=p0+1+v;PV(0,ZZ(to-row));row=to;
  int32_t of=a<nca?ca[a].off:0;if(nm){int32_t cd=0;if(WR){const uint8_t*q=r[27]+6;cd=(q[0]-48)*1000+(q[1]-48)*100+(q[2]-48)*10+q[3]-48;r[27]+=10;}if(a<nca)cd=row+of+sg(c,B_NAME,cd-row-of);else{uint32_t t=sy(c,B_NAME+1,cd/1000);cd=t*1000+un(c,B_NAME+2,cd%1000);}if(!WR){if(cd<0||cd>9999)return 3;uint8_t*q=w[27];memcpy(q,"Block ",6);q[6]=48+cd/1000;q[7]=48+cd/100%10;q[8]=48+cd/10%10;q[9]=48+cd%10;w[27]+=10;*w[26]++=11;}of=cd-row;}
  else{uint32_t l=un(c,B_NAME+3,GV(26));PV(26,l);if(l){if(!WR&&(uint32_t)(w[27]-w0[27])+l>cap)return 4;uint32_t pc=0;for(uint32_t j=1;j<l;j++){uint32_t b=WR?*r[27]++:0,hi=sy(c,B_NAME+8+(pc>>4),b>>4),lo=sy(c,B_NAME+24+hi,b&15);pc=hi<<4|lo;if(!WR)*w[27]++=pc;}}}
  if(a==nca){if(nca<32)nca++;a=nca-1;}while(a){ca[a]=ca[a-1];a--;}ca[0].k=k;ca[0].row=row;ca[0].off=of;
  // rings, lines, corners
  uint32_t np=un(c,B_POLY,GV(1)-1)+1;PV(1,np);int32_t a0=2147483647,a1=a0,a2=-a0,a3=-a0,fx0=0,fy0=0;uint32_t first=1;if(!WR&&np>B->polys)return 5;
  for(uint32_t q=0;q<np;q++){uint32_t nr=un(c,B_POLY+1+(q>0),GV(2)-1)+1;PV(2,nr);if(!WR&&nr>cap)return 5;for(uint32_t g=0;g<nr;g++){uint32_t na=un(c,B_POLY+4+(g>0)*2+(q>0),GV(3));PV(3,na);if(!WR&&na>cap)return 5;int32_t sx=0,sy_=0,pv=-1,fx=0,fy=0;uint32_t pk=0;
#define SAY(gr,cx,L) do{uint32_t h=GV(11);h=un(c,B_NODE+(cx),h);PV(11,h);int32_t ox=kx,oy=ky;if(h){if(h>nn)return 6;kx=N[2*(nn-h)];ky=N[2*(nn-h)+1];}else{uint32_t u_=0,v_=0,g_=(gr)?1:0;if(WR){u_=bnum(r[8],&bitr,*r[6]++);v_=bnum(r[8],&bitr,*r[7]++);}int32_t dx=UZ(u_),dy=UZ(v_);uint32_t cl;uint32_t kz=(cx)==0?0:sx||sy_?2:1;dx=sn(c,B_X+(g_*4+kz)*32+b32(sx<0?-sx:sx),dx,&cl);uint32_t c2;dy=sn(c,B_Y+(g_*64+cl)*32+b32(sy_<0?-sy_:sy_),dy,&c2);u_=ZZ(dx);v_=ZZ(dy);if(!WR){uint32_t b1=b32(u_),b2=b32(v_);*w[6]++=b1;*w[7]++=b2;bputs(bwz,&bitw,u_,b1);bputs(bwz,&bitw,v_,b2);if((bitw>>3)+16>cap+16)return 7;}\
 if(gr){double s=steps[(G[L]&127)-1];kx=(int32_t)__builtin_floor(E[4*(li)]+PH[2*(L)]/64.+dx*s+.5);ky=(int32_t)__builtin_floor(E[4*(li)+1]+PH[2*(L)+1]/64.+dy*s+.5);}else{kx=(int32_t)((uint32_t)kx+dx);ky=(int32_t)((uint32_t)ky+dy);}if(nn>=2*B->loc)return 8;N[2*nn]=kx;N[2*nn+1]=ky;nn++;}(void)ox;(void)oy;}while(0)
   for(uint32_t j=0;j<na;j++){uint32_t v=GV(4),li,bw,s=0;if(WR){if(v<2)s=v;else{uint32_t d=(v-2)>>1;s=RS(v-2);(void)d;}}s=sy(c,B_REF+(pk*4+MN(j,3))*4+MN(na-j,4)-1,s);uint32_t px,py;
    if(s>=2){uint32_t d=(s-2)>>1;bw=~s&1;if(d>=40){uint32_t t=d-39;d=39+(1u<<(t-1)|rb(c,t-1,(((v-2)>>1)-39)&((1u<<(t-1))-1)));}v=2+2*d+bw;PV(4,v);li=(pv>=0?pv-1:(int32_t)nl-1)+UZ(d);if(li>=nl)return 9;pv=li;pk=3+MN(d,3);const int32_t*e=E+4*li,*z=e+(bw?2:0),*y=e+(bw?0:2);if(!j){fx=z[0];fy=z[1];kx=z[0];ky=z[1];}sx=y[0]-z[0];sy_=y[1]-z[1];kx=y[0];ky=y[1];}
    else{v=s;PV(4,v);li=nl++;if(li>=B->loc)return 10;uint32_t ow=0;if(!v){bw=0;ow=no++;if(ow>=B->own)return 11;}else{uint32_t x=GV(5);bw=sy(c,B_EXT+(pk==2),x&1);x=un(c,B_EXT+2+(pk==2),x>>1)<<1|bw;PV(5,x);}
     int32_t*e=E+4*li;if(!j)SAY(0,0,0);int32_t bx=kx,by=ky;if(!v){e[0]=kx;e[1]=ky;}if(!j){fx=kx;fy=ky;}
     if(j==na-1){kx=fx;ky=fy;}else{int say=1;/* the next line is known already: its end is this end. The reader has to be told the next reference first, so it is said as a separate yes or no */uint32_t kn=0,qv=0;if(WR){const uint8_t*pq=r[4];uint32_t t=rvr(&pq);if(t>=2){t-=2;uint32_t q2=(int32_t)nl-1+UZ(t>>1);if(q2!=li){kn=1;qv=t;}}}
      uint32_t s2=kn?RS(qv)-1:0;/* 0: a new corner follows. Else the next reference, taken by the next turn of the loop */s2=sy(c,B_REF+112+MN(j,3)*4+MN(na-j,4)-1,s2);kn=s2;if(kn){uint32_t d=(s2-1)>>1;if(d>=40){uint32_t t=d-39;d=39+(1u<<(t-1)|rb(c,t-1,((qv>>1)-39)&((1u<<(t-1))-1)));}uint32_t b2=s2&1;uint32_t q2=(int32_t)nl-1+UZ(d);if(q2>=nl||q2==li)return 12;const int32_t*g2=E+4*q2+(b2?2:0);kx=g2[0];ky=g2[1];say=0;
       // finish this line, then the known one
       if(bw){e[2]=bx;e[3]=by;e[0]=kx;e[1]=ky;}else{e[0]=bx;e[1]=by;e[2]=kx;e[3]=ky;}ADD(e,li,bw);
       if(WR)rvr(&r[4]);else wvr(&w[4],2+2*d+b2);j++;li=q2;bw=b2;pv=q2;pk=3+MN(d,3);const int32_t*e2=E+4*li,*z=e2+(bw?2:0),*y=e2+(bw?0:2);sx=y[0]-z[0];sy_=y[1]-z[1];kx=y[0];ky=y[1];goto got;}
      if(say)SAY(!v&&(G[ow]&128),1+MN(j,3)*3+MN(pk,2),ow);}
     if(bw){e[2]=bx;e[3]=by;e[0]=kx;e[1]=ky;}else{e[0]=bx;e[1]=by;e[2]=kx;e[3]=ky;}sx=kx-bx;sy_=ky-by;pv=-1;pk=v?2:1;}
got:;ADD(E+4*li,li,bw);}}}
  // the label record, told by its difference from what the outline suggests
  {double w_=a2-a0,h_=a3-a1;uint8_t*z=Lz;uint32_t b[4];for(int j=0;j<4;j++){double S=j&1?Hh:W,O=j&1?w_:h_,q=O*(j&1?iH:iW);b[j]=WR?z[(2+j)*n+i]:0;b[j]=un(c,B_BOX+((j&1)*24+MN(ex2(q*q),23))*16+(j&1?sH:sW),b[j]);if(!WR)z[(2+j)*n+i]=b[j];}
   double bw=w_+(b[0]+b[2])*W/255,bh=h_+(b[1]+b[3])*Hh/255;double rp=MN(bw*K,bh)*.5;if(!(rp>=1))rp=1;if(rp>4e8)rp=4e8;uint32_t vi=(uint32_t)rp,e1=b32(vi)>5?b32(vi)-5:0,i1=e1*16+(vi>>e1);double as=bw*K/MX(bh,1);
   uint32_t e=WR?lq[i]:0,rr=WR?lq[n+i]:0;if(WR&&(rr>31||e&&rr<16||e>25))return 13;int32_t ix=e*16+rr;ix=i1+sg(c,B_ROOM+MN(ex2(as*as*4096),31),ix-(int32_t)i1);if(!WR){if(ix<0||ix>16*26+31)return 13;e=ix<32?0:(ix>>4)-1;rr=ix-16*e;er[2*i]=e;er[2*i+1]=rr;}
   double un_=(double)(1u<<e),iu=1/un_,R=rr*un_;double r1=ex2(R*R*256/MX(bw*K*bw*K,1)),r2=ex2(R*R*256/MX(bh*bh,1));int q1=clampi((int)r1,0,15),q2=clampi((int)r2,0,15);
   int32_t gx=(int32_t)__builtin_floor((a0+a2)*.5+((double)b[2]-b[0])*W/510/1-fx0+0.),gy=(int32_t)__builtin_floor((a1+a3)*.5+((double)b[3]-b[1])*Hh/510-fy0);gx=(int32_t)__builtin_floor(gx*iu+.5);gy=(int32_t)__builtin_floor(gy*iu+.5);
   int32_t x=WR?UZ(rvr(&lxq)):0,y=WR?UZ(rvr(&lyq)):0;x=gx+sg(c,B_SPOT+q1,x-gx);y=gy+sg(c,B_SPOT+16+q2,y-gy);if(!WR){wvr(&xw,ZZ(x));wvr(&yw,ZZ(y));}
   int32_t ar=WR?z[i]|z[n+i]<<8:0,ga=(int32_t)__builtin_floor(2000*lnd(1+bw*bh*K*.0099)+.5);ar=ga+sg(c,B_AREA+q1*16+q2,ar-ga);if(!WR){z[i]=ar;z[n+i]=ar>>8;}}
 }
 if(no!=B->own||nl!=B->loc)return 14;
 for(uint32_t g=0;g<B->ng;g++){uint32_t v=un(c,B_GRP,GV(12)-1)+1;PV(12,v);for(int j=0;j<4;j++){v=un(c,B_GRP+1+j,GV(13+j));PV(13+j,v);}uint32_t l=0;for(uint32_t k=0;k<B->NL;k++){v=un(c,B_SEG+k*20+MN(b32(l),19),GV(17+k));PV(17+k,v);l=v;}}
 if(!WR){uint8_t*q=w[28];for(uint32_t i=0;i<n;i++){q[i]=er[2*i];q[n+i]=er[2*i+1];}q+=2*n;memcpy(q,xs,xw-xs);q+=xw-xs;memcpy(q,ys,yw-ys);q+=yw-ys;memcpy(q,Lz,6*n);w[28]=q+6*n;w[8]=w0[8]+((bitw+7)>>3)+BTAIL;uint32_t t=128;for(int i=0;i<32;i++)t+=w[i]-w0[i];if(t!=cap){for(int i=0;i<32;i++)((uint32_t*)raw)[i]=w[i]-w0[i];return 100+t-cap;}uint8_t*o=raw+128;for(int i=0;i<32;i++){uint32_t z=w[i]-w0[i];((uint32_t*)raw)[i]=z;memcpy(o,w0[i],z);o+=z;}}
 brk_=mk;return 0;}

// ---- the numbers beside the shapes: each column may lean on others told before it. plan: per column [order, first helper or 255, told as difference 0/1, second helper or 255]; helper 254 = the same column, place before
#define KNUM(C) ((C)*36*36+300)
static inline uint32_t kc(int32_t v){return v<0?35:b32(v);}
// last: how many columns (in the order of the plan) are wanted; the others come out empty. got: length of what was written
static uint32_t nums(CO*c,uint32_t n,uint32_t C,const uint8_t*plan,uint8_t*raw,uint32_t cap,uint32_t last,uint32_t*got){uint32_t mk=brk_,st=n+4;int32_t*V0=alloc_(4*st*(C+1)+16),*Z=V0+1+C*st,*V=V0+1;memset(Z-1,0,4*st);const uint8_t**at=alloc_(4*C+4);uint32_t bk=C*36*36;uint64_t have=0;if(WR){const uint8_t*q=raw;for(uint32_t j=0;j<C;j++){at[j]=q;q+=10+q[8]*n;}}
 for(uint32_t t=0;t<last;t++){uint32_t j=plan[4*t],A=plan[4*t+1],df=plan[4*t+2],B2=plan[4*t+3];int32_t*v=V+j*st;v[-1]=0;double lo=0;uint32_t Wd=0,hole=0;have|=1ull<<j;
  if(WR){const uint8_t*q=at[j];memcpy(&lo,q,8);Wd=q[8];hole=q[9];if(Wd>6)return 1;if(!(lo>=0&&lo<2147483647.)||lo!=__builtin_floor(lo))return 2;for(uint32_t i=0;i<n;i++){uint64_t x=0;for(int b=Wd-1;b>=0;b--)x=x<<8|q[10+b*n+i];if(hole&&!x){v[i]=-1;continue;}x=x-hole+(uint64_t)lo;if(x>>31)return 3;v[i]=x;}}
  hole=sy(c,bk+t,hole);const int32_t*a=A==255?Z:A==254?v-1:V+A*st,*b=B2==255?Z:B2==254?v-1:V+B2*st;uint32_t k0=t*36*36;
  if(!hole&&df)for(uint32_t i=0;i<n;i++){int32_t x=a[i];uint32_t z,k=k0+kc(x)*36+kc(b[i]);if(x>=0)v[i]=x-sn(c,k,x-v[i],&z);else v[i]=un(c,k,v[i]);}
  else if(!hole)for(uint32_t i=0;i<n;i++)v[i]=un(c,k0+kc(a[i])*36+kc(b[i]),v[i]);
  else for(uint32_t i=0;i<n;i++){int32_t x=a[i];if(sy(c,bk+64+(x<0),v[i]<0)){v[i]=-1;continue;}uint32_t z,k=k0+kc(x)*36+kc(b[i]);if(df&&x>=0)v[i]=x-sn(c,k,x-v[i],&z);else v[i]=un(c,k,v[i]);}
  }
 if(!WR){uint8_t*o=raw;for(uint32_t j=0;j<C;j++){if((o-raw)+10>cap)return 4;if(!(have>>j&1)){memset(o,0,10);o+=10;continue;}const int32_t*v=V+j*st;int32_t lo=2147483647,hi=-1;for(uint32_t i=0;i<n;i++){int32_t x=v[i];hi=MX(hi,x);lo=(int32_t)MN((uint32_t)lo,(uint32_t)x);}uint32_t hole=0;for(uint32_t i=0;i<n;i++)hole|=v[i]<0;if(hi<0)lo=hi=0;uint32_t W=0;while(W<4&&(1ull<<(8*W))<=(uint64_t)hi-lo+hole)W++;if((o-raw)+10+W*n>cap)return 4;double d=lo;memcpy(o,&d,8);o[8]=W;o[9]=hole;o+=10;uint32_t s=lo-hole;if(hole){for(uint32_t b=0;b<W;b++,o+=n)for(uint32_t i=0;i<n;i++)o[i]=v[i]<0?0:((uint32_t)v[i]-s)>>(8*b);}else for(uint32_t b=0;b<W;b++,o+=n)for(uint32_t i=0;i<n;i++)o[i]=((uint32_t)v[i]-s)>>(8*b);}*got=o-raw;if(last==C&&*got!=cap)return 5;}
 brk_=mk;return 0;}
