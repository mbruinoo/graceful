// bigsearch.cpp: build random trees leaf by leaf, any waiting vertex next, keeping every intermediate line in a class:
//   mode G  : graceful only (single-leaf inserts, L)
//   mode C  : graceful or one defect (one length missing, one doubled), any band width
//   mode C1 : graceful or one defect with missing = doubled + 1
//   Cimm, C1imm: as C, C1 but a defect line must be repaired by the next insert (= L plus D moves through a one-defect intermediate)
// The final line must be graceful. DFS, children ordered: graceful first, then by fewest... ; node cap per start.
// usage: ./bigsearch MODE N TREES SEED NODECAP STARTS
#include <bits/stdc++.h>
using namespace std;
int n, MODE, IMM=0; vector<vector<int>> adj; long nodes, cap; mt19937 rng;
vector<int> line_, par; vector<char> placed;
bool okclass(int miss,int mv,int dv){ if(miss==0) return true; if(MODE==0||miss>1) return false; if(MODE==2) return mv==dv+1; return true; }
bool dfs(int m,bool def=false){
  if(m==n){ // graceful check
    vector<int> pos(n); for(int i=0;i<m;i++) pos[line_[i]]=i; vector<char> s(n,0); for(int i=0;i<m;i++) for(int v:adj[line_[i]]) if(pos[v]>i){ if(s[pos[v]-i]) return false; s[pos[v]-i]=1;} return true; }
  if(++nodes>cap) return false;
  vector<int> pos(n,-1); for(int i=0;i<m;i++) pos[line_[i]]=i;
  vector<pair<int,int>> E; for(int i=0;i<m;i++) for(int v:adj[line_[i]]) if(pos[v]>i) E.push_back({i,pos[v]});
  vector<int> waiting; for(int i=0;i<m;i++) for(int v:adj[line_[i]]) if(pos[v]<0) waiting.push_back(v);
  struct Ch{int key,g,w;}; vector<Ch> ch; vector<int> cnt(m+2);
  for(int g=0;g<=m;g++){ fill(cnt.begin(),cnt.end(),0); for(auto&e:E){ int a=e.first+(e.first>=g), b=e.second+(e.second>=g); cnt[b-a]++; }
    int miss=0,mv=0,dv=-1,dup=0; for(int l=1;l<=m;l++){ if(!cnt[l]){miss++;mv=l;} if(cnt[l]>1){dup+=cnt[l]-1; dv=l;} }
    if(miss>2) continue; // one new length can fix at most one missing
    for(int w:waiting){ int p=pos[par[w]]; int pp=p+(p>=g); int l=abs(pp-g); if(l<1||l>m) continue;
      int miss2=miss, mv2=mv, dv2=dv; if(!cnt[l]){ miss2--; if(miss2==1){ for(int q=1;q<=m;q++) if(!cnt[q]&&q!=l) mv2=q; } } else { dv2=l; }
      if(miss2==0){ ch.push_back({0,g,w}); continue; }
      if(miss2==1){ if(def && IMM) continue; int dd = cnt[l]?l:dv; if(!okclass(1,mv2,dd)) continue; ch.push_back({1,g,w}); } } }
  shuffle(ch.begin(),ch.end(),rng); stable_sort(ch.begin(),ch.end(),[](const Ch&a,const Ch&b){return a.key<b.key;});
  for(auto&c:ch){ line_.insert(line_.begin()+c.g,c.w); placed[c.w]=1; if(dfs(m+1,c.key==1)) return true; line_.erase(line_.begin()+c.g); placed[c.w]=0; if(nodes>cap) return false; }
  return false; }
int main(int argc,char**argv){
  string md=argv[1]; MODE= md=="G"?0: (md=="C"||md=="Cimm")?1:2; IMM=(md=="Cimm"||md=="C1imm"); n=atoi(argv[2]); int T=atoi(argv[3]); int seed=atoi(argv[4]); cap=atol(argv[5]); int S=atoi(argv[6]);
  mt19937 tr(seed); int built=0; long totnodes=0;
  for(int t=0;t<T;t++){ adj.assign(n,{}); for(int v=1;v<n;v++){ int u=tr()%v; adj[u].push_back(v); adj[v].push_back(u);} // random recursive tree
    bool ok=false; for(int s=0;s<S&&!ok;s++){ int u=tr()%n; int v=adj[u][tr()%adj[u].size()];
      par.assign(n,-1); vector<int> q={u}; vector<char> vis(n,0); vis[u]=1; for(size_t i=0;i<q.size();i++) for(int y:adj[q[i]]) if(!vis[y]){vis[y]=1;par[y]=q[i];q.push_back(y);}
      // root u, second vertex v must have parent u: ok since v adjacent to u
      line_={u,v}; placed.assign(n,0); placed[u]=placed[v]=1; nodes=0; rng.seed(seed*1000+t*10+s); ok=dfs(2); totnodes+=nodes; }
    built+=ok; }
  printf("mode %s n=%d trees=%d built=%d nodecap=%ld starts=%d total nodes %ld\n",argv[1],n,T,built,cap,S,totnodes);
}
