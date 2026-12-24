// Every place of every node, by search alone, no wishes: places n. Prints MISS lines; "exception" = the only node with two neighbours on an odd place.
#include "wide.h"
#include <omp.h>
int main(int c,char**a){int n=atoi(a[1]);std::vector<str>W;words(n,[&](const str&w){W.push_back(w);});long pl=0,lab=0,exc=0,miss=0,open=0;
  #pragma omp parallel reduction(+:pl,lab,exc,miss,open)
  {Search S;S.rng.seed(99+omp_get_thread_num());
  #pragma omp for schedule(dynamic,8)
  for(size_t i=0;i<W.size();i++){Tree T(W[i]);std::vector<u64> got(T.n,0);int two=0,wh=-1;for(int x=0;x<T.n;x++)if(T.deg[x]==2){two++;wh=x;}
    for(int v=0;v<T.n;v++)for(int t=0;t<T.sz[T.side[v]];t++){pl++;if(got[v]>>t&1)continue;
      if(two==1&&wh==v&&(t&1)){exc++;continue;} // impossible by hand (section 1)
      int r=S.run(T,v,t,-1,-1,300,3000);if(r<0)r=S.run(T,v,t,-1,-1,30000000,1);
      if(r==1){if(!S.valid())abort();lab++;for(int x=0;x<T.n;x++)got[x]|=1ull<<S.pl[x]|1ull<<(T.sz[T.side[x]]-1-S.pl[x]);}
      else{if(r==0)miss++;else open++;
        {
        #pragma omp critical
        printf("MISS %s %s of step %d place %d of 0..%d %s\n",W[i].c_str(),v<T.L?"node":"leaf",T.step[v]+1,t,T.sz[T.side[v]]-1,r==0?"impossible":"open");}}}}}
  printf("n=%d words %zu places %ld labellings %ld; parity exception %ld, otherwise missing %ld, open %ld\n",n,W.size(),pl,lab,exc,miss,open);}
