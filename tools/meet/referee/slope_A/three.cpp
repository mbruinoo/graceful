// q = 3: allowed demands p<=1, q=3 at 17..26 nodes that the tables lack, by complete search. usage: three TABLE(35 nodes)
#include "ref.h"
int main(int c,char**v){ static Tab T; T.load(v[1],NT); for(int n=17;n<=25;n++){ long im=0,un=0,late=0,al=0; 
  #pragma omp parallel for schedule(dynamic,8) reduction(+:im,un,late,al)
  for(long k=0;k<(long)T.cnt[n][0];k++){ W w=T.unrank(n,k); for(int p=0;p<2;p++){ if(!allowed(w,p,3)) continue; al++; if(T.row(n,k)[p]>>3&1) continue; Search S(k+1); Lab l; int r=S.run(w,p,3,l,20000000,3); if(r==1) late++; else if(r<0) un++; else { im++;
      #pragma omp critical
      printf("IMPOSSIBLE %d %s p=%d q=3\n",n,str(w).c_str(),p); } } }
  printf("n %d allowed %ld impossible %ld unknown %ld\n",n,al,im,un); fflush(stdout); } }
