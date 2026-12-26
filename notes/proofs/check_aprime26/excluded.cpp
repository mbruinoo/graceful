// Excluded means impossible: complete search of every excluded demand at LO..HI nodes. excluded LO HI
#include "tab.h"
int main(int c,char**v){ Tab T(1,1); for(int n=atoi(v[1]);n<=atoi(v[2]);n++){ vector<string> W; std::vector<std::pair<int,int>> D; every(T,n,[&](Word&w){ string s=w.str(); for(int p=0;p<w.A();p++) for(int q=0;q<w.G();q++) if(!((w.L&1)&&p==q)&&!allowed(s,p,q))
      #pragma omp critical
      { W.push_back(s); D.push_back({p,q}); } }); long met=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:met)
    for(size_t i=0;i<W.size();i++){ Search S; S.full=true; met+=S.find(W[i],D[i].first,D[i].second,1,0); } printf("%d nodes: excluded %zu, met %ld\n",n,W.size(),met); fflush(stdout); } }
