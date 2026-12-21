// Growth placement with a constraint on the three longest brackets.
// Labels 0..m-1. Bracket m-1 = (0,m-1). WLOG (reflection) bracket m-2 = (0,m-2).
// MODE 0: no constraint (plain growth placement, Conjecture B).
// MODE 1: bracket m-3 in {(0,m-3),(1,m-2)}, i.e. NOT (2,m-1): the three longest brackets
//         are not a path with the longest bracket in the middle.
// MODE 2: bracket m-3 = (0,m-3) (three longest brackets form a star).
// MODE 3: bracket m-3 = (1,m-2).
// MODE 10+j: the j longest brackets form a staircase prefix: p_{k} - p_{k+1} in {0,1}
//         for k = m-2 .. m-j (start slots p; Theorem 2 of the README). No reflection normalisation.
// MODE 99: for each tree print the largest j for which MODE 10+j succeeds (longest staircase
//         prefix of a growth placement; equivalently the free labels stay one run for j-1 steps).
// usage: prefsolve MODE [nodeLimit] < trees (one per line, "u v u v ...", 0-based)
#include <bits/stdc++.h>
using namespace std;
int n, MODE; int P[401]; vector<int> adj[400]; int lab[400]; bool used[401]; long long nodes, limit_;
mt19937 rng(12345);
int dfs(int k){
  if(k==0) return 1;
  if(++nodes>limit_) return -1;
  static thread_local int dummy; (void)dummy;
  vector<array<int,3>> C;
  for(int u=0;u<n;u++) if(lab[u]>=0){
    bool hasUn=false; for(int w:adj[u]) if(lab[w]<0){ hasUn=true; break; }
    if(!hasUn) continue;
    for(int s=-1;s<=1;s+=2){ int x=lab[u]+s*k; if(x<0||x>n-1||used[x]) continue;
      int st=min(lab[u],x);
      if(MODE>=10){ int j=MODE-10; if(k>=n-j && k<=n-2 && !(st==P[k+1]||st==P[k+1]+1)) continue; }
      else if(k==n-2 && !(lab[u]==0 && x==n-2)) continue;                // WLOG bracket m-2 = (0,m-2)
      if(k==n-3){ int a=min(lab[u],x), b=max(lab[u],x);
        if(MODE==1 && a==2 && MODE<10) continue;
        if(MODE==2 && a!=0) continue;
        if(MODE==3 && a!=1) continue; }
      for(int w:adj[u]) if(lab[w]<0) C.push_back({u,w,x}); }
  }
  shuffle(C.begin(),C.end(),rng);
  for(auto&c:C){ P[k]=min(lab[c[0]],c[2]); lab[c[1]]=c[2]; used[c[2]]=1; int r=dfs(k-1); if(r==1) return 1; lab[c[1]]=-1; used[c[2]]=0; if(r<0) return -1; }
  return 0;
}
int solve(long long lim){
  limit_=lim; nodes=0; bool hit=false;
  vector<pair<int,int>> es; for(int u=0;u<n;u++) for(int w:adj[u]) es.push_back({u,w});
  shuffle(es.begin(),es.end(),rng);
  for(auto e:es){ for(int i=0;i<n;i++) lab[i]=-1; memset(used,0,sizeof used);
    lab[e.first]=0; lab[e.second]=n-1; used[0]=used[n-1]=1; P[n-1]=0;
    int r=dfs(n-2); if(r==1) return 1; if(r<0){ hit=true; nodes=0; } }
  return hit?-1:0;
}
int main(int argc,char**argv){
  MODE=atoi(argv[1]); long long lim= argc>2? atoll(argv[2]) : 20000;
  string line; long long total=0, unres=0, none=0;
  while(getline(cin,line)){ if(line.empty()) continue; istringstream is(line); vector<int> e; int x; while(is>>x) e.push_back(x);
    n=e.size()/2+1; for(int i=0;i<n;i++) adj[i].clear();
    for(size_t i=0;i<e.size();i+=2){ adj[e[i]].push_back(e[i+1]); adj[e[i+1]].push_back(e[i]); }
    total++;
    if(MODE==99){ int best=-1; bool unk=false;
      for(int j=1;j<=n-1;j++){ MODE=10+j; int r=-1; long long L=lim; for(int t=0;t<6 && r<0;t++){ r=solve(L); L*=3; }
        MODE=99; if(r==1) best=j; else { if(r<0) unk=true; break; } }
      printf("%d%s %s\n",best,unk?"?":"",line.c_str()); fflush(stdout); continue; }
    int r=-1; long long L=lim;
    for(int t=0;t<8 && r<0;t++){ r=solve(L); L*=3; }
    if(r==0){ none++; printf("NONE (exhaustive) n=%d: %s\n",n,line.c_str()); }
    else if(r<0){ unres++; printf("UNRESOLVED n=%d: %s\n",n,line.c_str()); }
    fflush(stdout);
  }
  printf("mode=%d trees=%lld none=%lld unresolved=%lld\n",MODE,total,none,unres);
}
