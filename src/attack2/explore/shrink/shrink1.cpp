// One-clash shrink rule (author's play, via the efficiency session's src/shrink_clash.py), C++ port.
// State: placement with min 0, max K, at most ONE repeated bracket length.  Move: one dot to an empty slot, or swap two
// dots; the line never gets longer.  From which states is a graceful placement reachable?
//   (tree lines "n a b a b ..." on stdin)  ./shrink1 KMAX
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
int n,m,KMAX; vector<pair<int,int>> E; vector<int> ord,par;
static inline u64 enc(const int*p){u64 c=0;for(int i=0;i<n;i++)c|=(u64)p[i]<<(5*i);return c;}
static inline void dec(u64 c,int*p){for(int i=0;i<n;i++)p[i]=(c>>(5*i))&31;}
int P[16];
void gen(int i,unsigned occ,unsigned ds,int cl,int K,vector<u64>&out){
  if(i==n){ if((occ&1)&&(occ>>K&1)) out.push_back(enc(P)); return; }
  int v=ord[i];
  for(int t=0;t<=K;t++){ if(occ>>t&1)continue; unsigned nd=ds; int c=cl;
    if(i){int d=abs(t-P[par[v]]); if(ds>>d&1){ if(++c>1)continue; } nd|=1u<<d;}
    P[v]=t; gen(i+1,occ|1u<<t,nd,c,K,out);} }
int clash(const int*p){unsigned s=0;int c=0;for(auto&e:E){int d=abs(p[e.first]-p[e.second]);if(s>>d&1)c++;s|=1u<<d;}return c;}
int main(int argc,char**argv){ KMAX=atoi(argv[1]); string line; vector<u64> t0(32),s0(32),t1(32),s1(32); int tn=0;
  while(getline(cin,line)){ istringstream is(line); is>>n; m=n-1; E.clear(); int a,b; vector<vector<int>> adj(n);
    while(is>>a>>b){E.push_back({a,b});adj[a].push_back(b);adj[b].push_back(a);}
    ord.clear(); par.assign(n,-1); vector<int> seen(n,0); ord.push_back(0); seen[0]=1;
    for(size_t i=0;i<ord.size();i++) for(int w:adj[ord[i]]) if(!seen[w]){seen[w]=1;par[w]=ord[i];ord.push_back(w);}
    vector<vector<u64>> good(KMAX+1);
    for(int K=m;K<=KMAX;K++){ vector<u64> st; gen(0,0,0,0,K,st); sort(st.begin(),st.end());
      vector<char> g(st.size(),0); vector<size_t> q; int p[16],r[16];
      auto moves=[&](u64 c,bool seed){ dec(c,p);
        for(int v=0;v<n;v++) for(int t=-K;t<=2*K;t++){ if(t==p[v])continue;
            for(int i=0;i<n;i++)r[i]=p[i];
            for(int i=0;i<n;i++) if(p[i]==t){ if(i<v) goto nx; r[i]=p[v]; }
            r[v]=t; { int mn=99,mx=-99; for(int i=0;i<n;i++){mn=min(mn,r[i]);mx=max(mx,r[i]);} int sp=mx-mn; if(sp>K)continue;
              for(int i=0;i<n;i++)r[i]-=mn; if(clash(r)>1)continue; u64 e=enc(r);
              if(seed){ if(sp<K && binary_search(good[sp].begin(),good[sp].end(),e)) return true; }
              else if(sp==K){ size_t j=lower_bound(st.begin(),st.end(),e)-st.begin(); if(!g[j]){g[j]=1;q.push_back(j);} } }
            nx:; }
        return false; };
      for(size_t i=0;i<st.size();i++){ bool s; if(K==m){dec(st[i],p); s=clash(p)==0;} else s=moves(st[i],true); if(s){g[i]=1;q.push_back(i);} }
      while(!q.empty()){size_t x=q.back();q.pop_back();moves(st[x],false);}
      u64 b0=0,b1=0;
      for(size_t i=0;i<st.size();i++){ dec(st[i],p); int c=clash(p); if(g[i]) good[K].push_back(st[i]); (c?s1:s0)[K]++; if(!g[i]) (c?b1:b0)++; }
      t0[K]+=b0; t1[K]+=b1;
      if(b0||b1){ printf(" tree %d (edges",tn); for(auto&e:E)printf(" %d-%d",e.first,e.second); printf(") spare %d: stuck %llu clash-free, %llu one-clash\n",K-m,b0,b1); fflush(stdout);} }
    tn++; }
  printf("n=%d, at most one clash:",n); for(int K=m;K<=KMAX;K++) printf("  spare %d: stuck %llu of %llu clash-free, %llu of %llu one-clash;",K-m,t0[K],s0[K],t1[K],s1[K]); printf("\n"); }
