// mine.h : all lines for one pair of side sizes with their jump graph, distances, and request keys.
#pragma once
#include "grid.h"
static U mixh(U x){ x+=0x9e3779b97f4a7c15ull; x=(x^(x>>30))*0xbf58476d1ce4e5b9ull; x=(x^(x>>27))*0x94d049bb133111ebull; return x^(x>>31); }
// canonical 64-bit key of the tree rooted at r with marks (mark[v] small int): equal for isomorphic marked trees
static U tkey(const Line&L,int v,int p,const int*mk){ U h=0x1234567+mk[v]*77777ull; M m=L.ad[v]; while(m){int w=__builtin_ctz(m);m&=m-1; if(w!=p) h+=mixh(tkey(L,w,v,mk)); } return mixh(h); }
struct Graph{ int a,b,n; vector<U> K; vector<uint32_t> off,nb; vector<uint8_t> sm;
  void build(int A,int B,int cap){ a=A;b=B;n=a+b; Enum E; K=E.run(a,b,cap); off.assign(K.size()+1,0); nb.clear(); sm.clear(); for(size_t x=0;x<K.size();x++){ Line L; L.load(a,b,K[x]); L.jumps([&](int s,int i,int p,int q,int p2,int q2){ if(L.deg(p2)>=cap||L.deg(q2)>=cap) return; U k=setc(K[x],s,i); size_t z=lower_bound(K.begin(),K.end(),k)-K.begin(); if(z>=K.size()||K[z]!=k){fprintf(stderr,"missing\n");abort();} nb.push_back(z); sm.push_back(s); }); off[x+1]=nb.size(); } } };
// a request: root r (at most 2 edges) at its place t, optional pin at the outer end, optional pin at the inner end
static U reqkey(const Line&L,int r,int o,int i){ int mk[32]={0}; if(o>=0)mk[o]|=1; if(i>=0)mk[i]|=2; int t=r<L.a?r:r-L.a; return mixh(tkey(L,r,-1,mk)+t*1000003ull); }
static bool nonrigid(const Line&L,int r,M cuts,bool any){ for(int k=0;k<4;k++){int v=L.corner(k); if(v!=r&&L.leaf(v)) return true;} return any? cuts!=0 : (cuts>>r)&1; }
