// Referee A, THREE_STEPS: trees, rows and the definition. Written from the text of the page only.
#pragma once
#include <bits/stdc++.h>
using namespace std;
static const char *LET="eabcdfghijk"; const int NL=11;
static const vector<vector<int>> KIDS={{},{},{0},{0,0},{1},{2},{0,1},{0,2},{1,1},{1,2},{2,2}};
static inline int letid(char c){const char*p=strchr(LET,c); if(!p||!c){fprintf(stderr,"bad letter %c\n",c);exit(1);} return p-LET;}
static inline int lnodes(int l){ if(l==0)return 1; int s=2; for(int k:KIDS[l]) s+=1+k; return s; }
// tree of a stretch: cap (optional), then per letter: spine node, branch node, each child followed by its leaves
struct Stretch{ int n=0; vector<pair<int,int>> ed; vector<int> col; int first=-1,last=-1,cap=-1; };
static inline void build(const string&w,bool cap,Stretch&s){
  s.n=0; s.ed.clear(); s.col.clear(); s.first=s.last=s.cap=-1;
  auto node=[&](int par){ int x=s.n++; s.col.push_back(par<0?0:1-s.col[par]); if(par>=0)s.ed.push_back({par,x}); return x;};
  if(cap) s.cap=node(-1);
  int prev=s.cap;
  for(char c:w){ int l=letid(c); int u=node(prev); if(s.first<0)s.first=u; prev=u; s.last=u;
    if(l){ int v=node(u); for(int k:KIDS[l]){ int ch=node(v); for(int i=0;i<k;i++) node(ch);} } }
}
// sum labelling from the definition: each colour 0..size-1, edge sums 0..m-1 each once
static inline bool sumlab(const Stretch&s,const vector<int>&f){
  if((int)f.size()!=s.n) return false;
  int sz[2]={0,0}; for(int i=0;i<s.n;i++) sz[s.col[i]]++;
  vector<char> seen[2]; seen[0].assign(sz[0],0); seen[1].assign(sz[1],0);
  for(int i=0;i<s.n;i++){int c=s.col[i]; if(f[i]<0||f[i]>=sz[c]||seen[c][f[i]])return false; seen[c][f[i]]=1;}
  int m=s.ed.size(); if(m!=s.n-1) return false; vector<char> e(m,0);
  for(auto&pr:s.ed){int t=f[pr.first]+f[pr.second]; if(t<0||t>=m||e[t])return false; e[t]=1;}
  return true;
}
static inline int colsize(const Stretch&s,int c){int k=0; for(int x:s.col) k+=x==c; return k;}
