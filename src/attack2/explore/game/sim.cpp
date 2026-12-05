// Random play of the balance game, compared with uniform random labelled trees (Pruefer).
// Usage: sim n games [seed] [uniform]
//   mode R: each step choose uniformly among legal moves (x,y);
//   mode U (if 4th arg given, n<=30): uniform over complete games, via exact completion counts;
//   mode Q: random recursive tree (vertex i joins a uniform earlier vertex);
//   mode P: uniform random labelled tree on n vertices (Pruefer sequence).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u128; typedef unsigned long long u64;
int n,m; mt19937_64 rng;
struct Stats{ long long games=0, done=0; double leaves=0, maxdeg=0, diam=0, deg2=0; vector<double> degh=vector<double>(64,0); double centreDegFrac=0;
  void add(const vector<vector<int>>&adj){ done++; int N=adj.size(); int lv=0,md=0; for(auto&a:adj){ int d=a.size(); if(d==1) lv++; md=max(md,d); degh[min(d,63)]+=1.0/N; }
    leaves+=lv; maxdeg+=md;
    auto bfs=[&](int s,vector<int>&dist){ dist.assign(N,-1); dist[s]=0; deque<int> q{s}; int far=s; while(q.size()){int v=q.front();q.pop_front(); if(dist[v]>dist[far]) far=v; for(int u:adj[v]) if(dist[u]<0){dist[u]=dist[v]+1;q.push_back(u);} } return far; };
    vector<int> d; int a=bfs(0,d); int b=bfs(a,d); diam+=d[b]; }
  void print(const char*name){ printf("%s: games=%lld completed=%lld (%.5f)  mean leaves=%.3f (%.4f n)  mean maxdeg=%.3f  mean diameter=%.3f\n   degree fractions:",name,games,done,(double)done/games,leaves/done,leaves/done/n,maxdeg/done,diam/done);
    for(int d=1;d<=8;d++) printf(" d%d=%.4f",d,degh[d]/done); printf(" d>8=%.4f\n",[&]{double s=0;for(int d=9;d<64;d++) s+=degh[d];return s/done;}()); }
};
// exact completion counts (memo over reachable used sets of interior cells)
unordered_map<u64,u128> memo;
inline bool usedc(u64 S,int c){ if(c==0||c==m) return true; if(c<0||c>m) return false; return (S>>c)&1; }
u128 F(u64 S,int k){ if(k==0) return 1; auto it=memo.find(S); if(it!=memo.end()) return it->second; u128 t=0;
  for(int x=1;x<m;x++) if(!((S>>x)&1)){ int mult=usedc(S,x+k)+usedc(S,x-k); if(mult) t+=u128(mult)*F(S|(1ULL<<x),k-1); }
  memo[S]=t; return t; }
int main(int argc,char**argv){ n=atoi(argv[1]); m=n-1; long long G=atoll(argv[2]); rng.seed(argc>3?atoll(argv[3]):1); bool uni=argc>4;
  Stats R,U,P,Q;
  vector<char> used(n);
  for(long long g=0;g<G;g++){
    for(int mode=0;mode<(uni?2:1);mode++){
      fill(used.begin(),used.end(),0); used[0]=used[m]=1; vector<vector<int>> adj(n); adj[0].push_back(m); adj[m].push_back(0);
      u64 S=0; bool ok=true;
      for(int k=m-1;k>=1;k--){ vector<pair<int,int>> mv; vector<u128> w; u128 tot=0;
        for(int x=1;x<m;x++) if(!used[x]) for(int y: {x+k,x-k}) if(y>=0&&y<=m&&used[y]){ mv.push_back({x,y}); if(mode==1){ u128 f=F(S|(1ULL<<x),k-1); w.push_back(f); tot+=f; } }
        if(mv.empty()||(mode==1&&tot==0)){ ok=false; break; }
        int pick;
        if(mode==0) pick=rng()%mv.size(); else { u128 r=((u128)rng()<<64|rng())%tot; pick=0; while(r>=w[pick]){ r-=w[pick]; pick++; } }
        auto [x,y]=mv[pick]; used[x]=1; S|=1ULL<<x; adj[x].push_back(y); adj[y].push_back(x); }
      Stats&st= mode==0?R:U; st.games++; if(ok) st.add(adj);
    }
    // random recursive tree: vertex i attaches to a uniform earlier vertex
    { vector<vector<int>> adj(n); for(int i=1;i<n;i++){ int p=rng()%i; adj[i].push_back(p); adj[p].push_back(i);} Q.games++; Q.add(adj); }
    // Pruefer
    { vector<int> pr(n-2); for(auto&p:pr) p=rng()%n; vector<int> deg(n,1); for(int p:pr) deg[p]++; vector<vector<int>> adj(n);
      priority_queue<int,vector<int>,greater<int>> lf; for(int i=0;i<n;i++) if(deg[i]==1) lf.push(i);
      for(int p:pr){ int l=lf.top(); lf.pop(); adj[l].push_back(p); adj[p].push_back(l); if(--deg[p]==1) lf.push(p); }
      int a=lf.top(); lf.pop(); int b=lf.top(); adj[a].push_back(b); adj[b].push_back(a); P.games++; P.add(adj); }
  }
  printf("n=%d\n",n); R.print("random play     "); if(uni) U.print("uniform game    "); P.print("uniform labelled"); Q.print("random recursive");
}
