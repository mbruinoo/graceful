// Rule 2 on the planted double stars T = root - X - two centres with a and b leaves (solve.h).
// Also rule 1 on the pair (planted star a, planted star b). Usage: pds NMAX
#include <chrono>
#include "solve.h"
int main(int argc,char**argv){
  int N=atoi(argv[1]); Forest F; F.make({}); static Solver S;
  auto t0=std::chrono::steady_clock::now(); long double gmin=1e300;
  for(int n=7;n<=N;n++) for(int a=1;2*a<=n-4;a++){ int b=n-4-a;
    int x=F.make({F.make(std::vector<int>(a,0)),F.make(std::vector<int>(b,0))});
    int T=F.make({x}); int U=F.make({T});
    auto L=[&](int t){ std::vector<int> c=F.ch[t]; c.push_back(0); return S.run(F,F.make(c)); };
    long double p=L(T), q=L(U), f=1; long double g=L(x)/(L(F.make({F.make(std::vector<int>(a,0))}))*L(F.make({F.make(std::vector<int>(b,0))}))); if(g<gmin) gmin=g; for(int i=2;i<=a;i++) f*=i; for(int i=2;i<=b;i++) f*=i;
    printf("n=%2d a=%2d b=%2d  L(T)/a!b!=%.0Lf  L(up)/a!b!=%.0Lf  ratio %.6Lf%s\n",n,a,b,p/f,q/f,n*q/p,(n*q<p*(1-1e-12L))?"  BELOW":"");
    fflush(stdout);
    if(a==(n-4)/2) printf("   through n=%d: least rule 1 ratio on the pairs of planted stars (glued %d nodes) %.4Lf\n",n,n-1,gmin);
    if(std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()>400) return 0;
  }
}
