// Sum game solver, one tree at a time (trees from ../../../treegen.h).
// A sum-game labelling of a tree T with q = n-1 edges: a root edge x-y (x on side L, y on side R,
// both label 0); every other vertex gets a label >= 0; labels distinct within each side of the
// bipartition; the edge sums are 0..q-1, each once; and every non-root edge has a larger sum
// than the edge joining it to the root edge ("growth": edges in order of sum always form a subtree).
// Usage: sumsolve n MODE
//   MODE exist  : does every tree have one?  (prints failures)
//   MODE leaf   : for every tree and every leaf u: is there one in which u's edge has the largest sum?
//   MODE vertex : for every tree and every vertex v: is there one with v at label 0 (v = L_0)?
//   MODE edge   : for every tree and every edge: is there one with that edge as root?
//   MODE count  : number of labellings (root edge, side choice fixed by putting the lower-numbered
//                 endpoint... all labelled objects counted; slow)
#include <bits/stdc++.h>
#include "../../../treegen.h"
using namespace std;
typedef unsigned long long u64;
int n,q; vector<int> adj[64]; int side_[64], lab[64]; bool present[64];
u64 used[2]; long long cnt; bool countMode=false; int forcedLast=-1; long long nodes;
bool dfs(int t){
  nodes++;
  if(t==q){ if(countMode){cnt++; return false;} return true; }
  for(int v=0;v<n;v++) if(present[v] && lab[v]<=t){
    int nl=t-lab[v], s=1-side_[v];
    if(used[s]>>nl&1) continue;
    for(int w:adj[v]) if(!present[w]){
      if(forcedLast>=0 && w==forcedLast && t!=q-1) continue;
      present[w]=1; lab[w]=nl; side_[w]=s; used[s]|=1ull<<nl;
      bool r=dfs(t+1);
      present[w]=0; used[s]&=~(1ull<<nl);
      if(r) return true;
    }
  }
  return false;
}
bool solveRoot(int x,int y){ // x on L, y on R
  memset(present,0,sizeof present); used[0]=used[1]=1;
  present[x]=present[y]=1; lab[x]=lab[y]=0; side_[x]=0; side_[y]=1;
  if(forcedLast==x||forcedLast==y) { if(q!=1) return false; }
  return dfs(1);
}
int main(int argc,char**argv){
  n=atoi(argv[1]); q=n-1; string mode=argv[2];
  TreeGen g(n); vector<int> par; long long trees=0,bad=0, items=0, baditems=0;
  if(mode=="count") countMode=true;
  while(g.next()){
    g.parents(par); for(int i=0;i<n;i++) adj[i].clear();
    for(int i=1;i<n;i++){ adj[i].push_back(par[i]); adj[par[i]].push_back(i); }
    trees++;
    auto anyRoot=[&](){ for(int i=1;i<n;i++) if(solveRoot(i,par[i])) return true; return false; };
    if(mode=="exist"){ if(!anyRoot()){ bad++; printf("NO:"); for(int i=1;i<n;i++) printf(" %d-%d",par[i],i); puts(""); } }
    else if(mode=="count"){ cnt=0; for(int i=1;i<n;i++){ solveRoot(i,par[i]); solveRoot(par[i],i);} printf("%lld",cnt); for(int i=0;i<n;i++) printf(" %d",g.layout[i]); puts(""); }
    else if(mode=="leaf"){ for(int u=0;u<n;u++) if(adj[u].size()==1){ items++; forcedLast=u; bool ok=anyRoot(); forcedLast=-1;
        if(!ok){ baditems++; printf("LEAF %d:",u); for(int i=1;i<n;i++) printf(" %d-%d",par[i],i); puts(""); } } }
    else if(mode=="vertex"){ for(int v=0;v<n;v++){ items++; bool ok=false; for(int w:adj[v]) if(solveRoot(v,w)){ok=true;break;}
        if(!ok){ baditems++; } } }
    else if(mode=="edge"){ for(int i=1;i<n;i++){ items++; if(!solveRoot(i,par[i])) baditems++; } }
  }
  printf("n=%d trees=%lld no-labelling=%lld items=%lld failed-items=%lld nodes=%lld\n",n,trees,bad,items,baditems,nodes);
}
