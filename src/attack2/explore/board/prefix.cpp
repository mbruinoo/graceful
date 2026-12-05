// Prefix trees of the balance game.  Cells 0..m (m=n-1); 0 and m used and joined.
// With k cells unused, a move joins an unused x to a used y with |x-y| = k.
// For every depth j (moves made) and every reachable used-set S, collect the set
// T_j(S) of unlabelled trees (on j+2 vertices) built by plays reaching S, and
// Fin(S) = set of final trees of complete plays passing through S.
// Usage: prefix n [maxdepth] [dumpfile]
//   prints per depth: reachable S, completable S, distinct trees carried (all S / completable S),
//   number of unlabelled trees on j+2 vertices, and min/mean/max |T_j(S)|.
//   dumpfile (optional): lines "j S tid tid ..." and "F S tid ..." with tree ids, and "T tid canon".
#include <bits/stdc++.h>
using namespace std;
int n, m, D;
vector<vector<int>> adj;
unordered_map<string,int> tid; vector<string> tstr;
int getid(const string&s){ auto it=tid.find(s); if(it!=tid.end()) return it->second; int i=tstr.size(); tid[s]=i; tstr.push_back(s); return i; }
string canon(const vector<int>& verts){
  // tree on verts using adj
  unordered_map<int,int> deg; vector<int> layer; int rem=verts.size();
  for(int v:verts){ deg[v]=adj[v].size(); if(deg[v]<=1) layer.push_back(v); }
  unordered_set<int> gone;
  while(rem>2){ vector<int> nx; for(int v:layer){ gone.insert(v); rem--; for(int u:adj[v]) if(!gone.count(u) && --deg[u]==1) nx.push_back(u);} layer=nx; }
  function<string(int,int)> enc=[&](int v,int pa){ vector<string> ch; for(int u:adj[v]) if(u!=pa) ch.push_back(enc(u,v)); sort(ch.begin(),ch.end()); string s="("; for(auto&c:ch) s+=c; return s+")"; };
  if(layer.size()==1) return enc(layer[0],-1);
  string a=enc(layer[0],layer[1]), b=enc(layer[1],layer[0]); if(a>b) swap(a,b); return a+"|"+b;
}
vector<char> live; // live[S]: S (bitmask over cells) can be completed
map<pair<int,unsigned>, set<int>> TJ; map<unsigned,set<int>> FIN;
vector<unsigned> stackS; vector<int> verts;
unsigned FULL;
bool canComplete(unsigned S){ // memo over S
  static unordered_map<unsigned,char> memo; auto it=memo.find(S); if(it!=memo.end()) return it->second;
  if(S==FULL) return memo[S]=1;
  int k=m+1-__builtin_popcount(S);
  for(int x=0;x<=m;x++) if(!(S>>x&1)){ if((x+k<=m && (S>>(x+k)&1)) || (x-k>=0 && (S>>(x-k)&1))) if(canComplete(S|1u<<x)) return memo[S]=1; }
  return memo[S]=0;
}
bool LITE=false; vector<set<int>> LALL, LLIVE;
void dfs(unsigned S,int j){
  if(LITE){ int t=getid(canon(verts)); LALL[j].insert(t); if(canComplete(S)) LLIVE[j].insert(t); }
  else TJ[{j,S}].insert(getid(canon(verts)));
  stackS.push_back(S);
  if(S==FULL){ int f=getid(canon(verts)); for(unsigned T:stackS) FIN[T].insert(f); stackS.pop_back(); return; }
  if(j<D){
    int k=m+1-__builtin_popcount(S);
    for(int x=0;x<=m;x++) if(!(S>>x&1)) for(int y: {x+k,x-k}) if(y>=0&&y<=m&&(S>>y&1)){
      adj[x].push_back(y); adj[y].push_back(x); verts.push_back(x);
      dfs(S|1u<<x,j+1);
      verts.pop_back(); adj[y].pop_back(); adj[x].pop_back();
    }
  }
  stackS.pop_back();
}
int main(int argc,char**argv){
  n=atoi(argv[1]); m=n-1; D=argc>2?atoi(argv[2]):n-2; FULL=(m==31?0xffffffffu:((1u<<(m+1))-1));
  adj.assign(m+1,{}); adj[0].push_back(m); adj[m].push_back(0); verts={0,m};
  LITE=getenv("LITE")!=nullptr; LALL.resize(D+1); LLIVE.resize(D+1);
  dfs(1u|1u<<m,0);
  if(LITE){ for(int j=0;j<=D;j++) printf("LITE n=%d j=%d vtx=%d trees(all)=%zu trees(live)=%zu of %lld\n",n,j,j+2,LALL[j].size(),LLIVE[j].size(),
      (long long[]){0,1,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741,19320}[j+2]); return 0; }
  static const long long ntrees[]={0,1,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741,19320,48629,123867,317955,823065};
  printf("n=%d\n j  vtx  #S  #Slive  trees(all S)  trees(live S)  all-trees  min|T(S)|  mean  max\n",n);
  for(int j=0;j<=D;j++){
    set<int> all, liv; int cS=0,cL=0; long mn=1e9,mx=0; double sum=0;
    for(auto&e:TJ) if(e.first.first==j){ cS++; bool L=canComplete(e.first.second); if(L) cL++;
      for(int t:e.second){ all.insert(t); if(L) liv.insert(t);} long s=e.second.size(); mn=min(mn,s); mx=max(mx,s); sum+=s; }
    printf("%2d %4d %4d %6d %12zu %13zu %10lld %9ld %6.1f %5ld\n",j,j+2,cS,cL,all.size(),liv.size(),ntrees[j+2],mn,sum/cS,mx);
  }
  if(argc>3){ FILE*f=fopen(argv[3],"w");
    for(size_t i=0;i<tstr.size();i++) fprintf(f,"T %zu %s\n",i,tstr[i].c_str());
    for(auto&e:TJ){ fprintf(f,"J %d %u %d",e.first.first,e.first.second,(int)canComplete(e.first.second)); for(int t:e.second) fprintf(f," %d",t); fprintf(f,"\n"); }
    for(auto&e:FIN){ fprintf(f,"F %u",e.first); for(int t:e.second) fprintf(f," %d",t); fprintf(f,"\n"); }
    fclose(f);}
}
