// Referee A, own program. A labelling of a tree in "sum form": the two colour classes H and D
// are numbered from 0, and the sums over the edges are 0..B-2, once each. This is an alpha-labelling
// (D gets d-1-f, H gets d+f). Search: realise the sums 0,1,2,... in turn; complete if no step limit is hit.
#pragma once
#include <vector>
#include <string>
#include <cstdint>
#include <algorithm>
#include <random>
#include <cstdio>
#include <cstring>
#include <iostream>
using namespace std;
struct Tree{ int n=0; vector<vector<int>> g; vector<int> side;
  int add(int p){ g.push_back({}); int v=n++; if(p>=0){g[p].push_back(v);g[v].push_back(p);side.push_back(1-side[p]);} else side.push_back(0); return v; } };
// word letters 0 L P C; returns tree, spine first and last node
inline Tree wordTree(const string&w,bool lc,bool rc,int&e,int&t){
  Tree T; int prev=-1; e=t=-1; vector<int> sp;
  for(char c:w){ int v=T.add(prev); if(e<0)e=v; prev=t=v; sp.push_back(v);}
  for(size_t i=0;i<w.size();i++){ int v=sp[i]; char c=w[i];
    if(c=='L')T.add(v); else if(c=='P'){int x=T.add(v);T.add(x);} else if(c=='C'){int x=T.add(v);T.add(x);T.add(x);} }
  if(lc)T.add(e); if(rc)T.add(t); return T; }
struct Solver{
  const Tree&T; int B; int cnt[2]; vector<int> f; vector<int> at[2]; vector<char> used; long steps,limit; bool cut=false; mt19937*rng=nullptr;
  Solver(const Tree&T):T(T),B(T.n){ cnt[0]=cnt[1]=0; for(int s:T.side)cnt[s]++; f.assign(B,-1); at[0].assign(cnt[0],-1); at[1].assign(cnt[1],-1); used.assign(B+1,0);}
  bool put(int v,int x){ // caller must call undo when true
    int s=T.side[v]; if(x<0||x>=cnt[s]||f[v]>=0||at[s][x]>=0)return false;
    int k=0; bool ok=true; for(int u:T.g[v]) if(f[u]>=0){ int z=f[u]+x; if(z>B-2||used[z]){ok=false;break;} used[z]=1;k++; }
    if(!ok){ for(int u:T.g[v]) if(f[u]>=0){ if(!k)break; used[f[u]+x]=0;k--; } return false; }
    f[v]=x; at[s][x]=v; return true; }
  void undo(int v){ int x=f[v]; f[v]=-1; at[T.side[v]][x]=-1; for(int u:T.g[v]) if(f[u]>=0) used[f[u]+x]=0; }
  bool twin(int v){ // an equal unlabelled sibling leaf with smaller index exists
    if(T.g[v].size()!=1)return false; for(int u:T.g[T.g[v][0]]) if(u<v&&T.g[u].size()==1&&f[u]<0&&!pin[u])return true; return false; }
  vector<char> pin;
  bool rec(int s){ while(s<=B-2&&used[s])s++; if(s>B-2)return true;
    if(++steps>limit){cut=true;return false;}
    struct O{int u,x,v,y;}; vector<O> o;
    for(int p=max(0,s-cnt[1]+1);p<=min(s,cnt[0]-1);p++){ int q=s-p,u=at[0][p],v=at[1][q];
      if(u>=0&&v>=0)continue;
      if(u>=0){ for(int w:T.g[u]) if(f[w]<0&&!twin(w)) o.push_back({w,q,-1,0}); }
      else if(v>=0){ for(int w:T.g[v]) if(f[w]<0&&!twin(w)) o.push_back({w,p,-1,0}); }
      else for(int a=0;a<B;a++) if(T.side[a]==0&&f[a]<0) for(int b:T.g[a]) if(f[b]<0&&!twin(a)&&!twin(b)) o.push_back({a,p,b,q}); }
    if(rng) shuffle(o.begin(),o.end(),*rng);
    for(auto&c:o){ if(!put(c.u,c.x))continue; if(c.v<0||put(c.v,c.y)){ if(rec(s+1))return true; if(cut)return false; if(c.v>=0)undo(c.v);} undo(c.u); }
    return false; }
  // 1 found, 0 none (complete), -1 cut
  int run(vector<pair<int,int>> pins,long lim,mt19937*r=nullptr){ fill(f.begin(),f.end(),-1); for(int s:{0,1})fill(at[s].begin(),at[s].end(),-1); fill(used.begin(),used.end(),0); cut=false; steps=0; limit=lim; rng=r; pin.assign(B,0);
    for(auto&p:pins)pin[p.first]=1;
    for(auto&p:pins){ if(f[p.first]>=0){ if(f[p.first]!=p.second)return 0; continue;} if(!put(p.first,p.second))return 0; }
    if(rec(0)){ for(int v:f)if(v<0)return -2; return 1;} return cut?-1:0; }
  int solve(vector<pair<int,int>> pins,long lim,int restarts){ int r=run(pins,lim); if(r!=-1)return r; mt19937 g(12345); for(int i=0;i<restarts;i++){ r=run(pins,lim,&g); if(r!=-1)return r;} return -1; }
};
