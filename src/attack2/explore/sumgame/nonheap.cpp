// Bigraceful / odd-harmonious form ("sum labelling" without the growth condition):
// labels a(v) >= 0, injective within each side of the bipartition, edge sums = {0..q-1}.
// (Then the edge with sum 0 joins the two vertices with label 0.)
// Usage: nonheap n MODE   MODE = edge   : every edge xy can be the sum-0 edge?
//                         MODE = vertex : every vertex can have label 0?  (same thing up to choice of edge)
// Exhaustive backtracking in BFS order from x.  Prints the summary.
#include <bits/stdc++.h>
#include "../../../treegen.h"
using namespace std; typedef unsigned long long u64;
int n,q; vector<int> adj[64]; int ord_[64], par_[64], sd[64], lab[64]; u64 used[2], sums;
bool rec(int k){
  if(k==n) return true;
  int w=ord_[k], p=par_[w], s=sd[w], lp=lab[p];
  for(int l=1;l+lp<=q-1;l++){ if(used[s]>>l&1) continue; int t=l+lp; if(sums>>t&1) continue;
    used[s]|=1ull<<l; sums|=1ull<<t; lab[w]=l;
    if(rec(k+1)) return true;
    used[s]&=~(1ull<<l); sums&=~(1ull<<t); }
  return false; }
bool solve(int x,int y){
  // BFS from x with y first
  int h=0,tl=0; vector<char> seen(n,0); ord_[tl++]=x; seen[x]=1; sd[x]=0; par_[x]=-1;
  ord_[tl++]=y; seen[y]=1; sd[y]=1; par_[y]=x;
  while(h<tl){ int v=ord_[h++]; for(int w:adj[v]) if(!seen[w]){ seen[w]=1; sd[w]=1-sd[v]; par_[w]=v; ord_[tl++]=w; } }
  lab[x]=lab[y]=0; used[0]=used[1]=1; sums=1; return rec(2); }
int main(int argc,char**argv){ n=atoi(argv[1]); q=n-1; string mode=argv[2];
  TreeGen g(n); vector<int> par; long long trees=0,items=0,bad=0;
  while(g.next()){ trees++; g.parents(par); for(int i=0;i<n;i++) adj[i].clear();
    for(int i=1;i<n;i++){ adj[i].push_back(par[i]); adj[par[i]].push_back(i); }
    if(mode=="edge"){ for(int i=1;i<n;i++){ items++; if(!solve(i,par[i])){ bad++; if(bad<=5){ printf("edge %d-%d of",i,par[i]); for(int j=1;j<n;j++) printf(" %d-%d",par[j],j); puts("");} } } }
    else { for(int v=0;v<n;v++){ items++; bool ok=false; for(int w:adj[v]) if(solve(v,w)){ok=true;break;}
      if(!ok){ bad++; if(bad<=5){ printf("vertex %d of",v); for(int j=1;j<n;j++) printf(" %d-%d",par[j],j); puts("");} } } }
  }
  printf("n=%d trees=%lld items=%lld failed=%lld\n",n,trees,items,bad); }
