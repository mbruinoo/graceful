// Fast existence check for sum-game labellings (definition in sumsolve.cpp): randomised DFS with
// restarts and a growing node budget, then (if ever needed) an exhaustive search over all root edges.
// Every labelling found is re-verified from scratch by verify() (independent of the search state).
// Usage: sumfast n [part parts]      prints trees with no labelling and a summary line.
#include <bits/stdc++.h>
#include "../../../treegen.h"
using namespace std;
typedef unsigned long long u64;
int n,q; vector<int> adj[64]; int side_[64], lab[64]; bool present[64];
u64 used[2]; long long nodes, budget; mt19937_64 rng(12345); bool limited;
int order_[64]; int rootx, rooty; int forcedLast=-1, forced2=-1;
int dfs(int t){ // 1 found, 0 not found, -1 budget exceeded
  if(limited && ++nodes>budget) return -1;
  if(t==q) return 1;
  // candidate list
  int cv[64*64], cw[64*64], m=0;
  for(int ii=0;ii<n;ii++){ int v=order_[ii]; if(!present[v]||lab[v]>t) continue;
    int nl=t-lab[v], s=1-side_[v]; if(used[s]>>nl&1) continue;
    for(int w:adj[v]) if(!present[w]){ if(w==forcedLast && t!=q-1) continue; if(w==forced2 && t!=q-2) continue; cv[m]=v; cw[m]=w; m++; } }
  if(limited) for(int i=m-1;i>0;i--){ int j=rng()%(i+1); swap(cv[i],cv[j]); swap(cw[i],cw[j]); }
  for(int k=0;k<m;k++){ int v=cv[k], w=cw[k]; int nl=t-lab[v], s=1-side_[v];
    present[w]=1; lab[w]=nl; side_[w]=s; used[s]|=1ull<<nl;
    int r=dfs(t+1);
    present[w]=0; used[s]&=~(1ull<<nl);
    if(r) return r; }
  return 0;
}
int tryRoot(int x,int y){ if((x==forcedLast||y==forcedLast||x==forced2||y==forced2)&&q>2) return 0; memset(present,0,sizeof present); used[0]=used[1]=1;
  present[x]=present[y]=1; lab[x]=lab[y]=0; side_[x]=0; side_[y]=1; rootx=x; rooty=y; return dfs(1); }
bool verify(){ // independent check of the labelling in lab[]/side_[]
  for(int v=0;v<n;v++) for(int w:adj[v]) if(side_[v]==side_[w]) return false;
  for(int v=0;v<n;v++) for(int w=v+1;w<n;w++) if(side_[v]==side_[w]&&lab[v]==lab[w]) return false;
  vector<int> seen(q,0); vector<array<int,3>> E;
  for(int v=0;v<n;v++) for(int w:adj[v]) if(v<w){ int s=lab[v]+lab[w]; if(s<0||s>=q||seen[s]) return false; seen[s]=1; E.push_back({s,v,w}); }
  sort(E.begin(),E.end()); vector<char> in(n,0); // growth: in order of sum, exactly one endpoint new (after the first)
  in[E[0][1]]=in[E[0][2]]=1; if(lab[E[0][1]]||lab[E[0][2]]) return false;
  for(size_t i=1;i<E.size();i++){ int a=in[E[i][1]], b=in[E[i][2]]; if(a+b!=1) return false; in[E[i][1]]=in[E[i][2]]=1; }
  return true; }
int main(int argc,char**argv){
  n=atoi(argv[1]); q=n-1; int part=argc>3?atoi(argv[2]):0, parts=argc>3?atoi(argv[3]):1;
  TreeGen g(n); vector<int> par; long long idx=0, trees=0, bad=0, totnodes=0, maxnodes=0, exh=0;
  while(g.next()){ if((idx++)%parts!=part) continue; trees++;
    g.parents(par); for(int i=0;i<n;i++) adj[i].clear();
    for(int i=1;i<n;i++){ adj[i].push_back(par[i]); adj[par[i]].push_back(i); }
    for(int i=0;i<n;i++) order_[i]=i;
    vector<int> targets; if(getenv("LEAF")){ for(int u=0;u<n;u++) if(adj[u].size()==1) targets.push_back(u);} else targets.push_back(-1);
    vector<pair<int,int>> tg2; for(int tg:targets) tg2.push_back({tg,-1});
    if(getenv("LAST2")){ tg2.clear(); for(int u=0;u<n;u++) if(adj[u].size()==1) for(int z=0;z<n;z++) if(z!=u){ int dz=0; for(int w:adj[z]) if(w!=u) dz++; if(dz==1) tg2.push_back({u,z}); } }
    for(auto pr:tg2){ int tg=pr.first; forcedLast=tg; forced2=pr.second;
    bool ok=false; long long used_nodes=0;
    for(budget=200; budget<=(1LL<<22) && !ok; budget*=2){
      for(int rep=0;rep<4 && !ok;rep++){
        shuffle(order_,order_+n,rng); int e=1+rng()%(n-1); limited=true; nodes=0;
        int r=tryRoot(e,par[e]); used_nodes+=nodes; if(r==1) ok=true; } }
    if(!ok){ exh++; limited=false; for(int i=1;i<n&&!ok;i++) if(tryRoot(i,par[i])==1) ok=true; }
    if(ok && !verify()){ printf("VERIFY FAILED\n"); return 1; }
    totnodes+=used_nodes; maxnodes=max(maxnodes,used_nodes);
    if(ok && forcedLast>=0){ int mx=-1; for(int w:adj[forcedLast]) mx=lab[w]+lab[forcedLast]; if(mx!=q-1){ printf("LAST FAILED\n"); return 1; } }
    if(ok && getenv("PRINT")){ printf("SOL %d",forcedLast); for(int i=1;i<n;i++) printf(" %d-%d",par[i],i); printf(" |"); for(int v=0;v<n;v++) printf(" %c%d",side_[v]?'R':'L',lab[v]); puts(""); }
    if(!ok){ bad++; printf("NO (last=%d, second=%d):",forcedLast,forced2); for(int i=1;i<n;i++) printf(" %d-%d",par[i],i); puts(""); fflush(stdout);} } }
  printf("n=%d part %d/%d trees=%lld without=%lld exhaustive-fallbacks=%lld nodes total=%lld max=%lld\n",n,part,parts,trees,bad,exh,totnodes,maxnodes);
}
