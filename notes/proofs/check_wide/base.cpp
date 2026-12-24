// J(w,v) by search alone. base n [budget tries] [pairs-file]  -> lines BAD word v t fw lw (not settled), summary
// pairs-file: lines "word v"; then only those pairs. Without: all words of the class with n nodes.
#include "wide.h"
#include <omp.h>
#include <map>
#include <fstream>
#include <iostream>
int main(int c,char**a){bool dump=getenv("DUMP")!=nullptr; // DUMP=1: print the labellings too
 int n=atoi(a[1]);long bud=c>2?atol(a[2]):300;int tries=c>3?atoi(a[3]):400;
  std::vector<std::pair<str,std::vector<int>>> W;
  if(c>4){std::ifstream f(a[4]);str w;int v;std::map<str,std::vector<int>>m;while(f>>w>>v)if(nodes(w)==n)m[w].push_back(v);for(auto&p:m)W.push_back(p);}
  else words(n,[&](const str&w){W.push_back({w,{}});});
  long dem=0,lab=0,bad=0,exc=0,viol=0,imp=0;double t0=omp_get_wtime();
  #pragma omp parallel reduction(+:dem,lab,bad,exc,viol,imp)
  {Search S;S.rng.seed(777+omp_get_thread_num());std::vector<uint16_t> need,exm;
  #pragma omp for schedule(dynamic,4)
  for(size_t i=0;i<W.size();i++){Tree T(W[i].first);std::vector<int> vs=W[i].second;if(c<=4)for(int v=0;v<T.n;v++)vs.push_back(v);
    need.assign(T.n*64,0);exm.assign(T.n*64,0);
    for(int v:vs){Allow A(T.w,v);uint16_t full=(T.step[v]==0?0xF:0xFFFF)&(T.step[v]==T.L-1?0x1111:0xFFFF);
      for(int t=0;t<T.sz[T.side[v]];t++){uint16_t m=allowmask(A,t);need[v*64+t]=m;exm[v*64+t]=full&~m;dem+=__builtin_popcount(m);exc+=__builtin_popcount(full&~m);}}
    auto cover=[&](bool io){int p0=S.pl[0],p1=S.pl[T.L-1];int s0=T.sz[0],s1=T.sz[(T.L-1)&1];if(io){p0=s0-1-p0;p1=s1-1-p1;}
      int F=wishset(p0,s0),G=wishset(p1,s1);uint16_t mm=0;for(int f=0;f<4;f++)if(F>>f&1)mm|=G<<(4*f);
      for(int v:vs){int p=S.pl[v];if(io)p=T.sz[T.side[v]]-1-p;uint16_t m=mm;
        if(T.step[v]==0)m=(G);if(T.step[v]==T.L-1){m=0;if(T.step[v]==0)m=1;else for(int f=0;f<4;f++)if(F>>f&1)m|=1<<(4*f);}
        need[v*64+p]&=~m;if(exm[v*64+p]&m)viol++;}};
    for(int v:vs)for(int t=0;t<T.sz[T.side[v]];t++)for(int k=0;k<16;k++)if(need[v*64+t]>>k&1){
      int fw=T.step[v]==0?-1:k>>2,lw=T.step[v]==T.L-1?-1:k&3;
      int r=S.run(T,v,t,fw,lw,bud,tries);
      if(r==1){if(!S.valid()){fprintf(stderr,"INVALID\n");exit(1);}lab++;if(dump){
        #pragma omp critical
        {printf("LAB %s|",T.w.c_str());for(int x=0;x<T.n;x++)printf("%d ",S.pl[x]);puts("");}}
        cover(false);cover(true);
        if(need[v*64+t]>>k&1){fprintf(stderr,"NOT COVERED %s %d %d\n",T.w.c_str(),v,t);exit(1);}}
      else{bad++;if(r==0)imp++;need[v*64+t]&=~(1<<k);
        #pragma omp critical
        printf("BAD %s %d %d %d %d %s\n",T.w.c_str(),v,t,fw,lw,r==0?"impossible":"open");}
    }}
  }
  printf("n=%d words %zu demands %ld excluded %ld labellings %ld unsettled %ld (impossible %ld) excluded-but-met %ld  %.1fs\n",n,W.size(),dem,exc,lab,bad,imp,viol,omp_get_wtime()-t0);}
