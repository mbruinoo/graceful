// Referee A's own final check. stdin: int64 N, m, m triples (u v len), then N pairs int32 (labels). Knows nothing of rows.
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
static void rd(void*p,size_t n){ if(fread(p,1,n,stdin)!=n){puts("FAIL short input");exit(1);} }
static string canon(map<int,vector<pair<int,ll>>>&g,int v,int par){ vector<string> c; for(auto&e:g[v]) if(e.first!=par) c.push_back(to_string(e.second)+canon(g,e.first,v)); sort(c.begin(),c.end()); string s="("; for(auto&x:c)s+=x; return s+")"; }
static string best(map<int,vector<pair<int,ll>>>&g){ string b; for(auto&kv:g){ string s=canon(g,kv.first,-1); if(b.empty()||s<b)b=s; } return b; }
int main(){
  ll N,m; rd(&N,8); rd(&m,8);
  map<int,vector<pair<int,ll>>> want; for(ll i=0;i<m;i++){ll t[3]; rd(t,24); want[t[0]].push_back({(int)t[1],t[2]}); want[t[1]].push_back({(int)t[0],t[2]});}
  vector<int> par(N+1); iota(par.begin(),par.end(),0); vector<int> a(N+1,-1),b(N+1,-1); unordered_map<int,vector<int>> ex; vector<char> used(N+1,0);
  auto find=[&](int x){while(par[x]!=x){par[x]=par[par[x]];x=par[x];}return x;};
  auto add=[&](int u,int v){ if(a[u]<0)a[u]=v; else if(b[u]<0)b[u]=v; else ex[u].push_back(v); };
  static int32_t buf[1<<17]; ll done=0;
  while(done<N){ ll k=min<ll>(N-done,1<<16); rd(buf,8*k);
    for(ll i=0;i<k;i++){ll u=buf[2*i],v=buf[2*i+1]; if(u<0||v<0||u>N||v>N){puts("FAIL label range");return 1;}
      ll d=llabs(u-v); if(d<1||used[d]){printf("FAIL difference %lld repeated/zero\n",d);return 1;} used[d]=1;
      int x=find(u),y=find(v); if(x==y){puts("FAIL cycle");return 1;} par[x]=y; add(u,v); add(v,u);} done+=k; }
  if(getchar()!=EOF){puts("FAIL extra input");return 1;}
  // N edges, N+1 labels, acyclic => spanning tree, every label used
  auto nb=[&](int u){ vector<int> r; if(a[u]>=0)r.push_back(a[u]); if(b[u]>=0)r.push_back(b[u]); auto it=ex.find(u); if(it!=ex.end()) for(int v:it->second)r.push_back(v); return r; };
  auto deg=[&](int u){ int d=(a[u]>=0)+(b[u]>=0); if(b[u]>=0){auto it=ex.find(u); if(it!=ex.end())d+=it->second.size();} return d; };
  map<int,int> id; for(ll u=0;u<=N;u++){ if(deg(u)==0){puts("FAIL isolated label");return 1;} if(deg(u)!=2){int k=id.size(); id[u]=k;} }
  map<int,vector<pair<int,ll>>> got; ll tot=0;
  for(auto&kv:id){ for(int v:nb(kv.first)){ int p=kv.first,c=v; ll len=1; while(deg(c)==2){int n=a[c]==p?b[c]:a[c]; p=c;c=n;len++;} got[kv.second].push_back({id[c],len}); tot+=len; } }
  if(tot!=2*N){puts("FAIL paths");return 1;}
  if(got.size()!=want.size()){printf("FAIL special count %zu %zu\n",got.size(),want.size());return 1;}
  if(best(got)!=best(want)){puts("FAIL not the given tree");return 1;}
  printf("OK graceful: N=%lld, the given tree with all %lld stretch lengths\n",N,m); return 0; }
