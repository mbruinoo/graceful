// The balance game far from the middle ("stable regime", j < m/2): every used cell is near an
// end, cell a (left) = L_a, cell m-b (right) = R_b.  A move at time t (t = 0 is the starting
// edge L_0-R_0) joins L_a and R_b with a+b = t, exactly one of them new.  This is exactly the
// first j moves of the balance game on any n > 2j+2 cells.
// Usage: sumgame J     (trees with J+1 edges, J+2 vertices)
// Reports: unlabelled trees built; vertices that can be L_0 (anchors, as rooted trees);
//          edges that can be the starting edge (edge-rooted trees);
//          and whether the last edge (time J) can hang at each vertex ("leaf-at-v" test).
#include <bits/stdc++.h>
using namespace std;
int J; int NV;
vector<vector<int>> adj; vector<int> side, lab; // vertex info
unordered_set<string> U, RootV, RootE;
string encR(int v,int pa){ vector<string> ch; for(int u:adj[v]) if(u!=pa) ch.push_back(encR(u,v)); sort(ch.begin(),ch.end()); string s="("; for(auto&c:ch) s+=c; return s+")"; }
string canonU(){
  int nv=adj.size(); vector<int> deg(nv), layer; int rem=nv; vector<char> gone(nv,0);
  for(int i=0;i<nv;i++){ deg[i]=adj[i].size(); if(deg[i]<=1) layer.push_back(i);}
  while(rem>2){ vector<int> nx; for(int v:layer){ gone[v]=1; rem--; for(int u:adj[v]) if(!gone[u]&&--deg[u]==1) nx.push_back(u);} layer=nx; }
  if(layer.size()==1) return encR(layer[0],-1);
  string a=encR(layer[0],layer[1]), b=encR(layer[1],layer[0]); if(a>b) swap(a,b); return a+"|"+b;
}
int idL[64], idR[64];
void dfs(int t, unsigned long long A, unsigned long long B){
  if(t>J){ U.insert(canonU()); RootV.insert(encR(0,-1)); RootV.insert(encR(1,-1));
    string a=encR(0,1), b=encR(1,0); if(a>b) swap(a,b); RootE.insert(a+"|"+b); return; }
  for(int a=0;a<=t;a++){ int b=t-a; bool ha=A>>a&1, hb=B>>b&1; if(ha==hb) continue;
    int nv=adj.size(); adj.push_back({});
    int old = ha? idL[a] : idR[b];
    adj[nv].push_back(old); adj[old].push_back(nv);
    if(ha){ idR[b]=nv; dfs(t+1,A,B|1ull<<b); } else { idL[a]=nv; dfs(t+1,A|1ull<<a,B); }
    adj[old].pop_back(); adj.pop_back();
  }
}
int main(int c,char**v){ J=atoi(v[1]);
  adj.assign(2,{}); adj[0].push_back(1); adj[1].push_back(0); idL[0]=0; idR[0]=1;
  dfs(1,1,1);
  static const long long T[]={0,1,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741};
  static const long long R[]={0,1,1,2,4,9,20,48,115,286,719,1842,4766,12486,32973};
  printf("J=%d vertices=%d trees %zu/%lld  anchor-orbits %zu/%lld  root-edge classes %zu\n",J,J+2,U.size(),T[J+2],RootV.size(),R[J+2],RootE.size());
  if(getenv("SHOW")) for(auto&s:U) ;
}
