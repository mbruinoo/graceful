// Reverse search: does a given final line of T(a,b,L) have a build chain (single inserts and two-leaf inserts,
// graceful at every step)? Removes one leaf, or two leaves neither of which is the other's parent, keeping the
// restricted line graceful, down to two dots. Memo on the vertex set.
// input lines on stdin: names separated by spaces (A B w p1..pL x y); prints "OK <line>" + the removal order, or "NO <line>"
#include <bits/stdc++.h>
using namespace std;
typedef bitset<256> u64; // vertex set (up to 256 dots)
struct BH{ size_t operator()(const u64& b) const { return hash<string>()(b.to_string()); } };
int n; vector<int> par; vector<string> nm; unordered_set<u64,BH> dead; vector<vector<int>> rem; vector<int> chld;
bool grace(const u64& S){ int m=S.count(); vector<int> rank(n,-1); int r=0; for(int i=0;i<n;i++) if(S[i]) rank[i]=r++;
  vector<char> s(m,0); for(int i=0;i<n;i++) if(S[i] && par[i]>=0 && S[par[i]]){ int d=abs(rank[i]-rank[par[i]]); if(s[d]) return false; s[d]=1; } return true; }
bool dfs(u64 S){ int m=S.count(); if(m==2) return true; if(dead.count(S)) return false;
  // leaves of the induced subtree: vertices with degree 1 in S
  vector<int> deg(n,0); for(int i=0;i<n;i++) if(S[i]&&par[i]>=0&&S[par[i]]){deg[i]++;deg[par[i]]++;}
  vector<int> lv; for(int i=0;i<n;i++) if(S[i]&&deg[i]==1) lv.push_back(i);
  for(int v:lv){ u64 S2=S; S2[v]=0; if(grace(S2)){ rem.push_back({v}); if(dfs(S2)) return true; rem.pop_back(); } }
  if(m>=4) for(size_t i=0;i<lv.size();i++) for(size_t j=i+1;j<lv.size();j++){ int u=lv[i],v=lv[j];
    // both must hang on vertices that remain: not each other's neighbour
    if(par[u]==v||par[v]==u) continue; u64 S2=S; S2[u]=0; S2[v]=0; if(S2.count()<2) continue;
    if(grace(S2)){ rem.push_back({u,v}); if(dfs(S2)) return true; rem.pop_back(); } }
  dead.insert(S); return false; }
int main(){ string ln; while(getline(cin,ln)){ stringstream ss(ln); vector<string> v; string t; while(ss>>t) v.push_back(t); if(v.empty()) continue;
  n=v.size(); nm=v; par.assign(n,-1); map<string,int> id; for(int i=0;i<n;i++) if(v[i][0]!='x'&&v[i][0]!='y') id[v[i]]=i;
  int L=0; for(auto&s:v) if(s[0]=='p') L=max(L,atoi(s.c_str()+1));
  for(int i=0;i<n;i++){ string s=v[i]; if(s=="A"||s=="B"||s=="p1") par[i]=id["w"]; else if(s[0]=='p') par[i]=id["p"+to_string(atoi(s.c_str()+1)-1)];
    else if(s[0]=='x') par[i]=id["A"]; else if(s[0]=='y') par[i]=id["B"]; }
  dead.clear(); rem.clear(); u64 S; for(int i=0;i<n;i++) S[i]=1;
  if(!grace(S)){ printf("NOTGRACEFUL %s\n",ln.c_str()); continue; }
  if(dfs(S)){ printf("OK %s :",ln.c_str()); for(int k=rem.size()-1;k>=0;k--){ printf(" "); for(size_t q=0;q<rem[k].size();q++) printf("%s%s",q?"+":"",nm[rem[k][q]].c_str()); } printf("\n"); }
  else printf("NO %s\n",ln.c_str()); fflush(stdout); } }
