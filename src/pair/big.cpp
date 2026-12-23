// big.cpp n count seed budget : random trees (at most 3 edges per node), random root r (at most 2 edges), random u,
// random place t of r.  For each request that P(1) allows: exact search with a node budget.  Every line found is checked.
// Out: allowed, line found, shown impossible, unresolved.
#include "prop.h"
#include <random>
#include <functional>
string randtree(int n,mt19937&g){ // random recursive tree with degree cap 3 (not uniform; fine for a sample), name rooted at 0
  vector<vector<int>> ad(n); for(int v=1;v<n;v++){ int p; do p=g()%v; while(ad[p].size()>=3); ad[p].push_back(v); ad[v].push_back(p);} 
  function<string(int,int)> f=[&](int v,int p){ string s="("; for(int w:ad[v]) if(w!=p) s+=f(w,v); return s+")"; }; return f(0,-1); }
int main(int argc,char**argv){ int n=atoi(argv[1]),K=atoi(argv[2]); mt19937 g(atoi(argv[3])); long long B=atoll(argv[4]); bool FROM=getenv("FROM")!=0; long long REJ=getenv("REJ")?atoll(getenv("REJ")):0, rej[3]={0,0,0}; long long al=0,fd=0,im=0,un=0,bal=0;
  for(int k=0;k<K;k++){ string nm; if(FROM){ char b[16384]; if(scanf("%16383s",b)!=1) break; nm=b; } else nm=randtree(n,g); Tree T0=Tree::parse(nm); int r; do r=g()%n; while(T0.ad[r].size()>2); int u; do u=g()%n; while(u==r);
    // reroot at r and mark u
    function<string(int,int)> f=[&](int v,int p){ string s=v==u?"[":"("; for(int w:T0.ad[v]) if(w!=p) s+=f(w,v); return s+(v==u?"]":")"); }; string mn=f(r,-1);
    int uu=-1; Tree T=Tree::parse(mn,&uu); int t=g()%T.f(0); if(T.side[uu]==0&&t==0){k--;continue;} vector<int> pin(T.n,-1); pin[uu]=0; pin[0]=t; if(!Bal::ok(T,pin)) {k--;continue;} bal++;
    Prop P(T); if(!P.allow(pin,1)){ if(REJ){ Solver Q(T,1); int y=Q.solve(pin,REJ); rej[y+1]++; if(y==1){printf("RULE WRONG %s %d\n",mn.c_str(),t);} } continue;} al++; Solver S(T,k); int x=S.solve(pin,B); for(int a=0;a<20&&x<0;a++){ S.rnd=true; S.rng.seed(1000*k+a); x=S.solve(pin,B/4); } if(x==1) fd++; else if(x==0){ im++; printf("NONE %s %d\n",mn.c_str(),t);} else { un++; printf("UNRES %s %d\n",mn.c_str(),t);} fflush(stdout); }
  if(REJ) printf("rejected by P(1): checked unresolved %lld, no line %lld, line %lld\n",rej[0],rej[1],rej[2]); printf("n=%d balance-allowed %lld P1-allowed %lld found %lld impossible %lld unresolved %lld\n",n,bal,al,fd,im,un); }
