// Shrink test, C++ port of the efficiency session's src/shrink.py (author's playground idea, 18 Dec 2026).
// State: all-different placement of a tree, min label 0, max label K (K = m + spare).  Move: one dot to a free slot,
// brackets stay all different, span does not grow (renormalise to min 0).  Which states can reach a graceful one?
//   python3 -c "import networkx as nx;[print(n:=8,*[x for e in T.edges() for x in e]) for T in nx.nonisomorphic_trees(8)]" | ./shrink KMAX
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
int n,m,KMAX; vector<pair<int,int>> E; vector<int> ord,par;
static inline u64 enc(const int*p){u64 c=0;for(int i=0;i<n;i++)c|=(u64)p[i]<<(5*i);return c;}
static inline void dec(u64 c,int*p){for(int i=0;i<n;i++)p[i]=(c>>(5*i))&31;}
vector<vector<u64>> S; int P[16]; 
void gen(int i,unsigned occ,unsigned ds,int K,vector<u64>&out){
  if(i==n){ if((occ&1)&&(occ>>K&1)) out.push_back(enc(P)); return; }
  int v=ord[i];
  for(int t=0;t<=K;t++){ if(occ>>t&1)continue; unsigned nd=ds;
    if(i){int d=abs(t-P[par[v]]); if(ds>>d&1)continue; nd|=1u<<d;}
    P[v]=t; gen(i+1,occ|1u<<t,nd,K,out);} }
bool okp(const int*p){unsigned s=0;for(auto&e:E){int d=abs(p[e.first]-p[e.second]);if(s>>d&1)return false;s|=1u<<d;}return true;}
int main(int argc,char**argv){ KMAX=atoi(argv[1]); string line; vector<u64> tg(32),ts(32); int tn=0;
  while(getline(cin,line)){ istringstream is(line); is>>n; m=n-1; E.clear(); int a,b; vector<vector<int>> adj(n);
    while(is>>a>>b){E.push_back({a,b});adj[a].push_back(b);adj[b].push_back(a);}
    ord.clear(); par.assign(n,-1); vector<int> seen(n,0); ord.push_back(0); seen[0]=1;
    for(size_t i=0;i<ord.size();i++) for(int w:adj[ord[i]]) if(!seen[w]){seen[w]=1;par[w]=ord[i];ord.push_back(w);}
    vector<vector<u64>> good(KMAX+1); 
    for(int K=m;K<=KMAX;K++){ vector<u64> st; gen(0,0,0,K,st); sort(st.begin(),st.end());
      if(K==m){ good[K]=st; continue; }
      vector<char> g(st.size(),0); vector<size_t> q; int p[16],r[16];
      auto moves=[&](u64 c,bool seed,size_t idx){ dec(c,p);
        for(int v=0;v<n;v++){ int lo=99,hi=-1; unsigned occ=0; for(int i=0;i<n;i++) if(i!=v){lo=min(lo,p[i]);hi=max(hi,p[i]);occ|=1u<<p[i];}
          for(int t=hi-K;t<=lo+K;t++){ if(t==p[v]||(t>=0&&t<32&&(occ>>t&1)))continue; int mn=min(lo,t),mx=max(hi,t); int sp=mx-mn; if(sp>K)continue;
            for(int i=0;i<n;i++)r[i]=(i==v?t:p[i])-mn; if(!okp(r))continue; u64 e=enc(r);
            if(seed){ if(sp<K && binary_search(good[sp].begin(),good[sp].end(),e)) return true; }
            else if(sp==K){ size_t j=lower_bound(st.begin(),st.end(),e)-st.begin(); if(!g[j]){g[j]=1;q.push_back(j);} } } }
        return false; };
      for(size_t i=0;i<st.size();i++) if(moves(st[i],true,i)){g[i]=1;q.push_back(i);}
      while(!q.empty()){size_t x=q.back();q.pop_back();moves(st[x],false,x);}
      for(size_t i=0;i<st.size();i++) if(g[i]) good[K].push_back(st[i]);
      tg[K]+=good[K].size(); ts[K]+=st.size();
      if(good[K].size()<st.size()) { printf(" tree %d (edges",tn); for(auto&e:E)printf(" %d-%d",e.first,e.second); printf(") spare %d: %zu of %zu cannot reach\n",K-m,st.size()-good[K].size(),st.size()); fflush(stdout);} }
    tn++; }
  printf("n=%d:",n); for(int K=m+1;K<=KMAX;K++) printf("  spare %d: %llu/%llu",K-m,tg[K],ts[K]); printf("\n"); }
