// "Leaves last" tests for the sum game.  For a tree T and a sequence u_1..u_k of distinct leaves of T,
// ask for a sum-game labelling in which u_i is added at time q-k+i-1+1 (i.e. the last k edges, in order).
// MODE all   : every leaf of T, in a random order (RUNS orders per tree), requires T minus its leaves to have >= 2 vertices.
// MODE k3    : every ordered triple of leaves.
// Exhaustive DFS (no budget).   Usage: lastk n MODE [RUNS]
#include <bits/stdc++.h>
#include "../../../treegen.h"
using namespace std; typedef unsigned long long u64;
int n,q; vector<int> adj[64]; int sd[64], lab[64]; bool pres[64]; u64 used[2]; int forcedT[64]; // forcedT[v] = required time or -1
bool dfs(int t){ if(t==q) return true;
  for(int v=0;v<n;v++) if(pres[v]&&lab[v]<=t){ int nl=t-lab[v], s=1-sd[v]; if(used[s]>>nl&1) continue;
    for(int w:adj[v]) if(!pres[w]){ if(forcedT[w]>=0 && forcedT[w]!=t) continue;
      // a time reserved for someone else cannot be used by w
      pres[w]=1; lab[w]=nl; sd[w]=s; used[s]|=1ull<<nl; bool r=dfs(t+1); pres[w]=0; used[s]&=~(1ull<<nl); if(r) return true; } }
  return false; }
int reservedAt[64];
bool dfs2(int t){ if(t==q) return true;
  for(int v=0;v<n;v++) if(pres[v]&&lab[v]<=t){ int nl=t-lab[v], s=1-sd[v]; if(used[s]>>nl&1) continue;
    for(int w:adj[v]) if(!pres[w]){ if(forcedT[w]>=0 && forcedT[w]!=t) continue; if(forcedT[w]<0 && reservedAt[t]>=0) continue;
      pres[w]=1; lab[w]=nl; sd[w]=s; used[s]|=1ull<<nl; bool r=dfs2(t+1); pres[w]=0; used[s]&=~(1ull<<nl); if(r) return true; } }
  return false; }
bool solve(){ for(int t=0;t<64;t++) reservedAt[t]=-1; for(int v=0;v<n;v++) if(forcedT[v]>=0) reservedAt[forcedT[v]]=v;
  for(int x=0;x<n;x++) for(int y:adj[x]) if(x<y && forcedT[x]<0 && forcedT[y]<0){
    memset(pres,0,sizeof pres); used[0]=used[1]=1; pres[x]=pres[y]=1; lab[x]=lab[y]=0; sd[x]=0; sd[y]=1; if(dfs2(1)) return true; }
  return false; }
int main(int argc,char**argv){ n=atoi(argv[1]); q=n-1; string mode=argv[2]; int runs=argc>3?atoi(argv[3]):3; mt19937 rng(7);
  TreeGen g(n); vector<int> par; long long trees=0,items=0,bad=0;
  while(g.next()){ trees++; g.parents(par); for(int i=0;i<n;i++) adj[i].clear();
    for(int i=1;i<n;i++){ adj[i].push_back(par[i]); adj[par[i]].push_back(i); }
    vector<int> lv; for(int u=0;u<n;u++) if(adj[u].size()==1) lv.push_back(u);
    vector<vector<int>> seqs;
    if(mode=="all"){ if(n-(int)lv.size()<2) continue; for(int r=0;r<runs;r++){ shuffle(lv.begin(),lv.end(),rng); seqs.push_back(lv);} }
    else { for(int a:lv) for(int b:lv) for(int c:lv) if(a!=b&&b!=c&&a!=c && n-3>=2) seqs.push_back({a,b,c}); }
    for(auto&sq:seqs){ items++; for(int v=0;v<n;v++) forcedT[v]=-1; int k=sq.size(); for(int i=0;i<k;i++) forcedT[sq[i]]=q-k+i;
      if(!solve()){ bad++; if(bad<=4){ printf("FAIL seq"); for(int u:sq) printf(" %d",u); printf(" tree"); for(int i=1;i<n;i++) printf(" %d-%d",par[i],i); puts(""); } } } }
  printf("n=%d mode=%s trees=%lld sequences=%lld failed=%lld\n",n,mode.c_str(),trees,items,bad); }
