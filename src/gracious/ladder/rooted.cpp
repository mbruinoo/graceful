// for every tree, node p, k: which values can p take (p in the 'down' colour)? usage: rooted < trees
#include "lab.h"
int main(){ Tree T; map<int,array<long long,4>> R; map<int,string> ex; int n=0;
  while(T.read(cin)){ n=T.n; int m=n-1; vector<vector<int>> adj(n); for(int i=1;i<n;i++){adj[i].push_back(T.par[i]); adj[T.par[i]].push_back(i);}
    for(int p=0;p<n;p++){ // reroot at p, DFS order
      Tree U; U.n=n;U.m=m; U.par={-1};U.col={0}; vector<pair<int,int>> st; vector<int> idx(n,-1); idx[p]=0; for(int u:adj[p])st.push_back({u,p});
      while(!st.empty()){ auto [u,q]=st.back(); st.pop_back(); idx[u]=U.par.size(); U.par.push_back(idx[q]); U.col.push_back(!U.col[idx[q]]); for(int w:adj[u]) if(w!=q) st.push_back({w,u}); }
      for(int k=2;k<=2*m+1;k++){ Enum E(U,k); int nval=0,got=0; bool g0=false,g1=false; int a1=(((-m-2)%k)+k)%k;
        for(int a=0;a<k;a++){ if(!E.nv[a]) continue; nval++; bool ok=false; E.al[0]=1ULL<<a; E.cb=[&](const vector<int>&){ok=true;return false;}; E.run(); if(ok){got++; if(a==0)g0=true; if(a==a1)g1=true;} }
        auto&r=R[k]; r[0]++; if(got<nval) r[1]++; if(!g0) r[2]++; if(!g0&&!g1){ r[3]++; if(!ex.count(k)){ string s; for(int i=1;i<n;i++) s+=to_string(T.par[i])+" "; ex[k]="tree ["+s+"] node "+to_string(p);} } } } }
  for(auto&[k,r]:R) printf("n=%d k=%d (tree,node) %lld some-value-impossible %lld zero-impossible %lld leafstep-impossible %lld %s\n",n,k,r[0],r[1],r[2],r[3],ex[k].c_str()); }
