// Referee A, new trees (26 Dec 2026). Alpha-labelling search with chosen nodes on chosen places.
// stdin, one request per line:  n p1 .. p(n-1)  k  v1 t1 .. vk tk      (p_i < i is the parent of node i)
// place = position on the node's own colour class; edge sums must be 0..n-2, once each.
// stdout: the n places, or FAIL (search ran to its end: none exists), or LIMIT.
// Written from the definition; no code of the repository was opened.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
int n; vector<int> adj[400]; int col[400],pl[400],sz[2]; int at[2][400]; int cnt[800]; long long nodes,lim; mt19937 rng(1);
bool put(int v,int p){ // place v on p; false if a sum repeats or is out of range (undo by caller via take)
  pl[v]=p; at[col[v]][p]=v; bool ok=true;
  for(int u:adj[v]) if(pl[u]>=0){ if(cnt[pl[u]+p]++) ok=false; }
  return ok; }
void take(int v){ int p=pl[v]; for(int u:adj[v]) if(pl[u]>=0) cnt[pl[u]+p]--; at[col[v]][p]=-1; pl[v]=-1; }
int rec(int k){ // sums < k are done. 1 found, 0 none, -1 limit
  while(k<=n-2&&cnt[k])k++;
  if(k>n-2) return 1;
  if(++nodes>lim) return -1;
  struct M{int v,p,w,q;}; vector<M> a,b;
  for(int i=max(0,k-sz[1]+1);i<=k&&i<sz[0];i++){ int j=k-i; int u=at[0][i],w=at[1][j];
    if(u>=0&&w>=0) continue;
    if(u>=0){ for(int x:adj[u]) if(pl[x]<0) a.push_back({x,j,-1,0}); }
    else if(w>=0){ for(int x:adj[w]) if(pl[x]<0) a.push_back({x,i,-1,0}); }
    else for(int x=0;x<n;x++) if(col[x]==0&&pl[x]<0) for(int y:adj[x]) if(pl[y]<0) b.push_back({x,i,y,j}); }
  shuffle(a.begin(),a.end(),rng); shuffle(b.begin(),b.end(),rng); a.insert(a.end(),b.begin(),b.end());
  for(auto&m:a){ bool ok=put(m.v,m.p); if(m.w>=0) ok=put(m.w,m.q)&&ok;
    // no sum below k may appear twice; a new sum below k would be a repeat, so counting is enough
    int r=0; if(ok) r=rec(k); if(r==1) return 1;
    if(m.w>=0) take(m.w); take(m.v); if(r<0) return -1; }
  return 0; }
int main(int c,char**v){ long long L=c>1?atoll(v[1]):200000; int tries=c>2?atoi(v[2]):60;
  while(scanf("%d",&n)==1){ for(int i=0;i<n;i++) adj[i].clear(); col[0]=0; sz[0]=1; sz[1]=0;
    for(int i=1;i<n;i++){ int p; if(scanf("%d",&p)!=1) return 1; adj[i].push_back(p); adj[p].push_back(i); col[i]=1-col[p]; sz[col[i]]++; }
    int k; if(scanf("%d",&k)!=1) return 1; vector<pair<int,int>> f(k); for(auto&x:f) if(scanf("%d %d",&x.first,&x.second)!=2) return 1;
    int res=-1;
    for(int t=0;t<tries&&res<0;t++){ for(int i=0;i<n;i++) pl[i]=-1; for(int s=0;s<2;s++) for(int i=0;i<400;i++) at[s][i]=-1; for(int i=0;i<800;i++) cnt[i]=0;
      bool ok=true; bool flip=t&1; // odd tries: turned inside out, so that the fixed place is met late
      for(auto x:f){ int p=flip?sz[col[x.first]]-1-x.second:x.second; if(p<0||p>=sz[col[x.first]]||at[col[x.first]][p]>=0){ok=false;break;} ok=put(x.first,p)&&ok; }
      if(!ok){res=0;break;} nodes=0; lim=tries==1?L:L>>(max(0,6-t/4)); res=rec(0);
      if(res==1&&flip) for(int i=0;i<n;i++) pl[i]=sz[col[i]]-1-pl[i]; }
    if(res==1){ for(int i=0;i<n;i++) printf("%d ",pl[i]); puts(""); } else puts(res?"LIMIT":"FAIL"); fflush(stdout); } }
