// Lead: is q >= 4 enough beyond 38 nodes? Every word of n nodes, p<=1, 4 <= q < mu(n): what the tables lack is searched.
// usage: flat TABLE N PART PARTS
#include "ref.h"
int main(int c,char**v){ static Tab T; T.load(v[1],NT); int n=atoi(v[2]); long pt=atol(v[3]),ps=atol(v[4]),K=T.cnt[n][0],al=0,ms=0,ok=0,im=0,un=0; double t0=omp_get_wtime();
  #pragma omp parallel for schedule(dynamic,256) reduction(+:al,ms,ok,im,un)
  for(long k=pt;k<K;k+=ps){ W w=T.unrank(n,k); Sz s=sizes(w); int G=(s.L&1)?s.A:s.B; const u32*M=T.row(n,k); for(int p=0;p<2;p++) for(int q=4;q<mu(n)&&q<G;q++){ if(!allowed(w,p,q)) continue; al++; if(M[p]>>q&1) continue; ms++; Search S(k+1); Lab l; int r=S.run(w,p,q,l,100,60); if(r==1&&verify(w,l,p,q)) ok++; else { (r==0?im:un)++;
      #pragma omp critical
      printf("OPEN %s %d %d %s\n",str(w).c_str(),p,q,r?"unknown":"impossible"); } } }
  printf("n %d part %ld/%ld allowed %ld not in tables %ld labelled %ld impossible %ld unknown %ld %.0fs\n",n,pt,ps,al,ms,ok,im,un,omp_get_wtime()-t0); }
