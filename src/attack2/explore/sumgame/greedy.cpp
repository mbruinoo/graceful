// Search-free rules for the sum game: at each time t take the best available move by a fixed key
// (no backtracking); the root edge is tried over all edges and both sides.  Counts trees solved.
// Keys (lexicographic, smaller first):  see KEY below.  Usage: greedy n
#include <bits/stdc++.h>
#include "../../../treegen.h"
using namespace std; typedef unsigned long long u64;
int n,q; vector<int> adj[64]; int sd[64], lab[64]; bool pres[64]; u64 used[2]; int sub[64][64]; // sub[v][w]: size of w's side when edge vw removed
int dfsz(int w,int p){ int s=1; for(int x:adj[w]) if(x!=p) s+=dfsz(x,w); return s; }
int rule;
bool run(int x,int y){ memset(pres,0,sizeof pres); used[0]=used[1]=1; pres[x]=pres[y]=1; lab[x]=lab[y]=0; sd[x]=0; sd[y]=1;
  for(int t=1;t<q;t++){ long long bestk=LLONG_MAX; int bv=-1,bw=-1;
    for(int v=0;v<n;v++) if(pres[v]&&lab[v]<=t){ int nl=t-lab[v], s=1-sd[v]; if(used[s]>>nl&1) continue;
      int rem=0; for(int w:adj[v]) if(!pres[w]) rem+=sub[v][w];
      for(int w:adj[v]) if(!pres[w]){ long long k;
        switch(rule){
          case 0: k= -(long long)sub[v][w]*64 + v; break;                 // biggest new subtree first
          case 1: k= (long long)sub[v][w]*64 + v; break;                  // smallest new subtree first
          case 2: k= -(long long)rem*4096 - sub[v][w]*64 + v; break;      // vertex with most pending work, then biggest
          case 3: k= (long long)lab[v]*4096 - sub[v][w]*64 + v; break;   // lowest-label vertex, biggest subtree
          case 4: k= -(long long)lab[v]*4096 - sub[v][w]*64 + v; break;  // highest-label vertex
          case 5: k= -(long long)rem*4096 + sub[v][w]*64 + v; break;      // most pending work, smallest subtree
          case 6: k= -(long long)rem*262144 - (long long)lab[v]*4096 + sub[v][w]*64 + v; break; // pending, then highest label, then smallest
          case 7: k= -(long long)rem*262144 - (long long)lab[v]*4096 - sub[v][w]*64 + v; break;
          case 8: k= -(long long)lab[v]*262144 - (long long)rem*4096 + sub[v][w]*64 + v; break; // highest label, then pending
          default: k= -(long long)(rem-sub[v][w])*4096 + sub[v][w]*64 + v;  // most pending work left after this move
        }
        if(k<bestk){bestk=k;bv=v;bw=w;} } }
    if(bv<0) return false;
    int nl=t-lab[bv], s=1-sd[bv]; pres[bw]=1; lab[bw]=nl; sd[bw]=s; used[s]|=1ull<<nl; }
  return true; }
int main(int argc,char**argv){ n=atoi(argv[1]); q=n-1;
  for(rule=(getenv("R0")?atoi(getenv("R0")):0);rule<(getenv("R1")?atoi(getenv("R1")):10);rule++){ TreeGen g(n); vector<int> par; long long trees=0, ok=0;
    while(g.next()){ trees++; g.parents(par); for(int i=0;i<n;i++) adj[i].clear();
      for(int i=1;i<n;i++){ adj[i].push_back(par[i]); adj[par[i]].push_back(i); }
      for(int v=0;v<n;v++) for(int w:adj[v]) sub[v][w]=dfsz(w,v);
      bool good=false; for(int i=1;i<n&&!good;i++) good = run(i,par[i]);
      ok+=good; if(!good && getenv("SHOWFAIL")){ printf("FAIL rule %d:",rule); for(int i=1;i<n;i++) printf(" %d-%d",par[i],i); puts(""); } }
    printf("n=%d rule %d: %lld / %lld trees\n",n,rule,ok,trees); } }
