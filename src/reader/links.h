// Links between places, tight: for each place the places it is linked with, in order, and how many. Copyright (c) 2026 LFC Foundry. MIT License.
#define LG0 64
#define LGN (16*8*8*12*3)
#define LC0 (LG0+LGN)
#define KLINK (LC0+8*8*12*8)
// n rows from row r0 of N places; pop: size class of every place on the other side; own: how busy each of these rows is (a class); st: n+1 starts; to, much: the links. cap: room for links
static uint32_t links(CO*c,uint32_t n,uint32_t r0,uint32_t N,const uint8_t*pop,const uint32_t*tot,uint32_t*st,uint32_t*to,uint32_t*much,uint32_t cap){uint32_t at=0,pd=0;if(!WR)st[0]=0;
 for(uint32_t i=0;i<n;i++){uint32_t d=un(c,MN(cl_(pd),40),WR?st[i+1]-st[i]:0);pd=d;if(d>cap-at)return 1;st[i+1]=at+d;if(!d)continue;const uint32_t D=MN(cl_(d>>3),15),W=MN(cl_(tot[i]/d),15);
  // the two rows before: does one of them have the next place
  const uint32_t*a=i?to+st[i-1]:to,*ae=to+at,*b=i>1?to+st[i-2]:a,*be=a;if(!i)ae=a;if(i<2)be=b;
  uint32_t g1=0,g2=0,k1=0,cl=0,cu;int32_t f=sn(c,48,WR?(int32_t)(to[at]-(r0+i)):0,&cu);uint32_t q=r0+i+f;if(q>=N)return 2;
  for(uint32_t j=0;j<d;j++){uint32_t g=0;if(j){cl=q+1;if(cl>=N)return 3;while(a<ae&&*a<cl)a++;while(b<be&&*b<cl)b++;uint32_t h=(a<ae&&*a==cl)+(b<be&&*b==cl);
#if WR
    g=to[at+j]-cl;
#endif
    g=un(c,LG0+(((MN(cl_(g1),23)*2/3*8+MN(cl_(g2)>>1,7))*8+(D>>1))*12+(pop[cl]>>1))*3+h,g);q=cl+g;if(q<cl||q>=N)return 4;}
   uint32_t m=un(c,LC0+((MN(cl_(g)>>1,7)*8+MN(k1,7))*12+(pop[q]>>1))*8+(W>>1),WR?much[at+j]-1:0);k1=m;g2=g1;g1=g;to[at+j]=q;much[at+j]=m+1;}
  at+=d;}
 return 0;}
