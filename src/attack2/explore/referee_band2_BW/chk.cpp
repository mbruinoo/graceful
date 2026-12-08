// Independent checker: does D(BETA; s_1..s_k) have a buildable placement with c at 0?
// Forward DFS over insertions (graceful check by definition), c-position pruning (c at 0 never shifts).
#include <bits/stdc++.h>
using namespace std;
typedef vector<pair<int,int>> Edges; // a<b
int BETA, K; vector<int> S; int maxs, Ntot;
unordered_set<string> seen; long long nodes, LIMIT;
bool graceful(const Edges&e){int m=e.size();vector<char>u(m+1,0);for(auto&p:e){int d=p.second-p.first;if(d<1||d>m||u[d])return false;u[d]=1;}return true;}
// feasibility of tree (edges e, labels 0..m) with centre c (label) or none (-1)
bool feasible(const Edges&e,int m,int c){
  int n=m+1; vector<vector<int>> adj(n); for(auto&p:e){adj[p.first].push_back(p.second);adj[p.second].push_back(p.first);}
  if(c<0){ // star with centre of degree j<=maxs (edge: j=1)
    int mx=0; for(int v=0;v<n;v++) mx=max(mx,(int)adj[v].size());
    int cnt=0; for(int v=0;v<n;v++) if((int)adj[v].size()>=2) cnt++;
    if(cnt>1) return false; return mx<=maxs; }
  vector<int> cnt; int N=adj[c].size();
  for(int u:adj[c]){ int ch=adj[u].size()-1; for(int w:adj[u]) if(w!=c && adj[w].size()!=1) return false; if(ch>0) cnt.push_back(ch);}
  if(N>BETA+K||(int)cnt.size()>K) return false;
  sort(cnt.rbegin(),cnt.rend()); vector<int> s=S; sort(s.rbegin(),s.rend());
  for(size_t i=0;i<cnt.size();i++) if(cnt[i]>s[i]) return false;
  return true;}
string key(const Edges&e,int c){string s;for(auto&p:e){s+=char(p.first);s+=char(p.second);}s+=char(c+1);return s;}
bool finalok(const Edges&e,int m,int c){ if(m+1!=Ntot||c!=0) return false; return feasible(e,m,c); } // sum argument => exact
Edges witness; 
bool dfs(Edges e,int m,int c){
  if(++nodes>LIMIT) return false;
  if(m+1==Ntot){ if(finalok(e,m,c)){witness=e;return true;} return false;}
  string k=key(e,c); if(!seen.insert(k).second) return false;
  for(int g=(c>=0?1:0); g<=m+1; g++){
    for(int u=0;u<=m;u++){
      Edges f; f.reserve(e.size()+1);
      for(auto&p:e){int a=p.first+(p.first>=g),b=p.second+(p.second>=g);f.push_back({a,b});}
      int uu=u+(u>=g); f.push_back({min(uu,g),max(uu,g)});
      if(!graceful(f)) continue;
      sort(f.begin(),f.end());
      int cc=c>=0?c+(c>=g):-1; if(cc>=0&&c==0&&g==0) continue;
      // option: c unset -> keep None; or designate new leaf as c
      if(c<0){ if(feasible(f,m+1,-1)&&dfs(f,m+1,-1)) return true;
               if(feasible(f,m+1,g)&&g==0&&dfs(f,m+1,g)) return true; }
      else { if(feasible(f,m+1,cc)&&dfs(f,m+1,cc)) return true; }
    }
  }
  return false;}
int main(int argc,char**argv){
  BETA=atoi(argv[1]); LIMIT=atoll(argv[2]); for(int i=3;i<argc;i++)S.push_back(atoi(argv[i])); K=S.size(); maxs=*max_element(S.begin(),S.end());
  Ntot=1+BETA+K; for(int x:S)Ntot+=x;
  bool ok=false;
  // initial edge 0-1 ; c in {none, 0, 1}. c=1 impossible (c must end at 0, label only grows) so c in {none,0}
  Edges e0={{0,1}};
  nodes=0; ok=dfs(e0,1,-1)|| (nodes<=LIMIT && dfs(e0,1,0));
  if(ok){ printf("YES n=%d nodes=%lld edges:",Ntot,nodes); for(auto&p:witness)printf(" %d-%d",p.first,p.second); puts(""); }
  else printf("%s n=%d nodes=%lld\n", nodes>LIMIT?"UNKNOWN":"NO", Ntot, nodes);
}
