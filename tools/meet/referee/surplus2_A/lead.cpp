// own lead: words without 000 that are OUTSIDE class U2 (surplus 3 or more whichever way the sides are named): every allowed demand, by search only.
// usage: lead n [part of]
#include "core.h"
static void lab(const Word&w,const Lab&p,std::vector<u64>&S){ int E=2*(w.L-1),m0=w.m[0],me=w.m[(w.L-1)&1]; for(int in=0;in<2;in++){ int f=in?m0-1-p[0]:p[0],e=in?me-1-p[E]:p[E]; for(int v=0;v<2*w.L;v++) if(p[v]>=0){ int t=in?w.m[sideOf(v)]-1-p[v]:p[v]; for(int i=0;i<16;i++) if(((v>>1)==0||wishOK(i>>2,f,m0))&&((v>>1)==w.L-1||wishOK(i&3,e,me))) S[16*v+i]|=1ull<<t; } } }
int main(int c,char**v){ int n=atoi(v[1]),part=c>2?atoi(v[2]):0,of=c>3?atoi(v[3]):1; std::vector<Vec> all,W; allWords(n,all,99); for(auto&a:all){ Vec r(a.rbegin(),a.rend()); if(a<=r&&!inClass(a)) W.push_back(a); } long nd=0,nf=0,no=0,nw=0,mx=0; double t0=omp_get_wtime();
  #pragma omp parallel for schedule(dynamic,1) reduction(+:nd,nf,no,nw,mx)
  for(size_t i=part;i<W.size();i+=of){ Word w(W[i]); nw++; int L=w.L; std::vector<u64> S(32*L,0); Search F(i); F.init(w);
    for(int x=0;x<2*L;x++) if(isNode(w,x)) for(int j=0;j<16;j++){ if(((x>>1)==0&&(j>>2))||((x>>1)==L-1&&(j&3))) continue; for(int t=0;t<w.m[sideOf(x)];t++){ if(!allowedD(w,x,t,j>>2,j&3)){ if(S[16*x+j]>>t&1) mx++; continue; } nd++; if(S[16*x+j]>>t&1) continue; u64 m1=wishMask(j>>2,w.m[0]),m2=wishMask(j&3,w.m[(L-1)&1]);
        if(F.find(x,t,m1,m2,20,200)||F.find(x,t,m1,m2,1000,1500)){ nf++; lab(w,F.p,S); } else { no++;
          #pragma omp critical
          printf("OPEN %s node %d place %d wishes %d %d\n",w.str().c_str(),x,t,j>>2,j&3); } } } }
  printf("n=%d words outside U2 %zu, done %ld, allowed demands %ld, labellings %ld, open %ld, excluded but met %ld, %.0fs\n",n,W.size(),nw,nd,nf,no,mx,omp_get_wtime()-t0); }
