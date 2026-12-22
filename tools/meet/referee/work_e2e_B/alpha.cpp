// alpha.cpp N : every labelling of every tree on n <= N nodes with labels 0..n-1, edge lengths 1..n-1 and a throat
// (all edges run from {0..k-1} to {k..n-1}), by direct enumeration. For every such labelling and every choice of root,
// record the slot of the root counted from the outside of its own side.
// Output, one line per rooted tree that has at least one: name n far mask  then per slot t: "t:labels" (labels of the nodes in the preorder
// of the name; root side = low side). Trees with no such labelling are absent.
// Referee B of src/e2e. Shares no code with src/e2e.
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <map>
#include <algorithm>
using namespace std;
int n,k; vector<int> adj[20]; struct R{int far;unsigned mask;map<int,vector<int>> w;}; map<string,R> T;
int dsu[20]; int find(int x){while(dsu[x]!=x)x=dsu[x];return x;}
string canon(int u,int p,vector<int>&ord){ vector<pair<string,vector<int>>> c; for(int w:adj[u]) if(w!=p){vector<int> o;string s=canon(w,u,o);c.push_back({s,o});}
  sort(c.begin(),c.end()); string s="("; ord={u}; for(auto&x:c){s+=x.first;ord.insert(ord.end(),x.second.begin(),x.second.end());} return s+")"; }
void leafcase(){ for(int r=0;r<n;r++){ vector<int> o; string s=canon(r,-1,o); bool low=r<k; int t=low?r:n-1-r,f=low?k:n-k; R&e=T[s]; e.far=f; e.mask|=1u<<t;
   if(!e.w.count(t)){ if(!low) for(int&x:o)x=n-1-x; e.w[t]=o; } } }
void rec(int l){ if(!l){leafcase();return;} for(int a=max(0,k-l);a<k&&a+l<n;a++){int b=a+l; int x=find(a),y=find(b); if(x==y)continue; dsu[x]=y; adj[a].push_back(b);adj[b].push_back(a); rec(l-1); adj[a].pop_back();adj[b].pop_back(); dsu[x]=x;} }
int main(int c,char**v){ int N=atoi(v[1]); printf("() 1 1 1 0:0\n");
 for(n=2;n<=N;n++){ T.clear(); for(k=1;k<=n/2+0||k<n;k++){ for(int i=0;i<n;i++){dsu[i]=i;adj[i].clear();} rec(n-1);} 
  for(auto&p:T){ printf("%s %d %d %u",p.first.c_str(),n,p.second.far,p.second.mask); for(auto&q:p.second.w){printf(" %d:",q.first);for(size_t i=0;i<q.second.size();i++)printf(i?",%d":"%d",q.second[i]);} puts(""); } } }
