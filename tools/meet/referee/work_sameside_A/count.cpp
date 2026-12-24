#include "common.h"
int main(){for(int n=20;n<=26;n++){auto W=words(n);long pairs=0,al=0,wc=0;for(auto&w:W){string r(w.rbegin(),w.rend());if(r<w)continue;wc++;Tree T(w);
 for(int v=0;v<n;v++){pairs++;int a=T.step[v]!=0,b=T.step[v]!=T.L-1;for(int t=0;t<T.sz[T.side[v]];t++)for(int qa=0;qa<(a?4:1);qa++)for(int qb=0;qb<(b?4:1);qb++)al+=allowed(T,v,t,a?qa:-1,b?qb:-1);}}
 printf("n=%d words %zu (%ld) pairs %ld allowed %ld\n",n,W.size(),wc,pairs,al);}}
