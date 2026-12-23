// width.cpp N K LINES TRIES SEED : K random true requests at N nodes (random trees with at most 3 edges per node, r with at
// most 2, u at the outer end, balance allows it); up to LINES different lines per request by the exact solver of
// src/pair with restarts; each taken apart TRIES times.  Reports the least number of debts open at once per request.
#include "../pair/core.h"
#define mixh mixh2
#include "width.h"
static string rt(int n,mt19937&g){ vector<vector<int>> ad(n); for(int v=1;v<n;v++){ int p; do p=g()%v; while(ad[p].size()>=3); ad[p].push_back(v); ad[v].push_back(p);} int r; do r=g()%n; while(ad[r].size()>2); function<string(int,int)> f=[&](int v,int p){ string s="("; for(int w:ad[v]) if(w!=p) s+=f(w,v); return s+")"; }; return f(r,-1); }
int main(int c,char**v){ int n=atoi(v[1]),K=atoi(v[2]),LN=atoi(v[3]),TR=atoi(v[4]); mt19937 g(atoi(v[5])); map<int,int> H; int done=0,none=0,skip=0; double sj=0; double so=0; while(done<K&&skip<200*K){ Tree T=Tree::parse(rt(n,g)); int u=1+g()%(n-1),t=g()%T.f(0); vector<int> pin(n,-1); pin[u]=0; if(T.side[u]==0&&t==0)continue; pin[0]=t; if(!Bal::ok(T,pin)){skip++;continue;} Solver S(T,1); S.rnd=true; int best=99,bj=0; bool any=false; for(int l=0;l<LN;l++){ S.rng.seed(g()); int x=S.solve(pin,300000); if(x==0)break; if(x<0)continue; any=true; Gen G; G.r=0; G.ad=T.ad; G.A.resize(T.sz[0]); G.B.resize(T.sz[1]); for(int w=0;w<n;w++) (T.side[w]?G.B:G.A)[S.pos[w]]=w; for(int k=0;k<TR;k++){ Res R=takeapart(G,g,u,-1); if(R.ok&&R.open<best){best=R.open;bj=R.jumps;} } }
    if(!any){skip++;continue;} done++; if(best==99) none++; else {H[best]++; so+=best; sj+=bj;} }
  printf("n=%d requests %d, never taken apart %d, mean least open debts %.2f, mean jumps %.1f; by least open debts:",n,done,none,so/max(1,done-none),sj/max(1,done-none)); for(auto&[k,x]:H) printf(" %d:%d",k,x); puts(""); }
