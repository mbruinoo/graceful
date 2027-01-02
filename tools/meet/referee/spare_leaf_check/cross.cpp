// Method 2 run on all small cases, printed in the same form as enum.cpp, to compare.
// Usage: cross M
#include <set>
#include "solve.h"
int main(int argc,char**argv){
  int M=atoi(argv[1]); Forest F; F.all(M+1); static Solver S;
  std::map<int,long double> memo;
  auto L=[&](int t){ auto it=memo.find(t); if(it!=memo.end()) return it->second;
    std::vector<int> c=F.ch[t]; c.push_back(0); long double v=S.run(F,F.make(c)); memo[t]=v; return v; };
  for(int n=1;n<=M;n++){
    long double mn=1e300; for(int t:F.by[n]) mn=std::min(mn,L(t));
    printf("n=%2d rooted trees %6zu  min L %.0Lf\n",n,F.by[n].size(),mn);
    if(n>=2){ long double best=1e300; long below=0;
      for(int t:F.by[n-1]){ long double r=(n-1)*L(F.make({t}))/L(t); if(r<1-1e-12) below++; best=std::min(best,r);}
      printf("   rule 2, T of %d nodes: below %ld  least %.6Lf\n",n-1,below,best); }
    if(n>=3){ long double best=1e300,best2=1e300; long below=0,pairs=0;
      for(int a=2;a<=(n+1)/2;a++){ int b=n+1-a;
        for(size_t i=0;i<F.by[a].size();i++) for(size_t j=(a==b?i:0);j<F.by[b].size();j++){
          int x=F.by[a][i],y=F.by[b][j]; std::vector<int> c=F.ch[x]; c.insert(c.end(),F.ch[y].begin(),F.ch[y].end());
          long double r=L(F.make(c))/(L(x)*L(y)); pairs++; if(r<1-1e-12) below++; best=std::min(best,r);
          auto star=[&](int s){ for(int q:F.ch[s]) if(q!=0) return false; return true; };
          if(!star(x)&&!star(y)) best2=std::min(best2,r); } }
      printf("   rule 1, glued %d nodes: pairs %ld below %ld  least %.6Lf",n,pairs,below,best);
      if(best2<1e299) printf("  (no middle star: %.6Lf)",best2); printf("\n"); }
    fflush(stdout);
  }
}
