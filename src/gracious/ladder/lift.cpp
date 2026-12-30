// for every k-gracious labelling f: is there a qk-gracious f' = f mod k ?  usage: lift k q < trees
#include "lab.h"
int main(int c,char**v){ int k=atoi(v[1]),q=atoi(v[2]); Tree T; int id=0; long long G=0,Gn=0,Gp=0;
  while(T.read(cin)){ long long tot=0,no=0,par=0; bool odd=true; for(int d:T.deg) if(d%2==0) odd=false;
    int M=q*k; long long N=0; for(int x=0;x<=T.m;x++) N+=(x%M)/k; long long S=(long long)T.m*(T.m+1)/2;
    vector<int> ex;
    Enum E(T,k); E.cb=[&](const vector<int>&f){ tot++;
      bool ok=false; Enum L(T,M); for(int i=0;i<T.n;i++){ uint64_t a=0; for(int t=0;t<q;t++) a|=1ULL<<(f[i]+t*k); L.al[i]=a; }
      L.cb=[&](const vector<int>&){ ok=true; return false; }; L.run();
      // parity test (q=2): sum_v (+-deg) f(v) = S - k N  mod 2k
      long long s=0; for(int i=0;i<T.n;i++) s+=(T.col[i]?1:-1)*T.deg[i]*f[i];
      bool pass = !(odd&&q==2) || ((s-(S-(long long)k*N))%M+M)%M==0;
      if(!ok){ no++; if(!pass) par++; if(pass&&ex.empty()) ex=f; } else if(!pass){ fprintf(stderr,"PARITY WRONG\n"); exit(1);}
      return true; };
    E.run(); printf("tree %d n %d allodd %d total %lld nolift %lld parity %lld\n",id++,T.n,odd,tot,no,par); }
}
