#pragma once
#include "common.h"
// Walk in the space of alpha-labellings of one tree: free a small set of nodes, refill places and sums exactly, accept or reject.
struct Rng{u64 s;u32 operator()(){s^=s<<13;s^=s>>7;s^=s<<17;return s>>20;} double f(){return (*this)()/4294967296.0;}};
struct Lns{ const Tree&T; Rng&r; vector<int> pl; int nx[128]; vector<int> U; int m; u64 fr[2],sm; int budget; bool inU[128];
  vector<int> best; 
  Lns(const Tree&t,Rng&q):T(t),r(q){zig();}
  void zig(){ // classical zigzag labelling: spine edge i, leaves in between. Sums increase along the spine.
    pl.assign(T.n,0); int k[2]={0,0}; // place nodes of each side in order of discovery: spine node i, then leaf of i-? 
    // sides filled in order: for step i: node i itself is placed after leaf of step i-1 (same side)
    for(int i=0;i<T.L;i++){ pl[i]=k[i&1]++; if(T.leafof[i]>=0) pl[T.leafof[i]]=k[!(i&1)]++; } }
  bool rec(int i){ if(i==m)return true; if(--budget<0)return false;
    // choose the free node with a placed neighbour and fewest options? keep simple: static order U
    int x=U[i],S=T.side[x]; u64 c=fr[S]; int np=0,ps[4]; for(int y:T.adj[x])if(!inU[y]){c&=sm>>pl[y];ps[np++]=pl[y];}
    while(c){ int k=__builtin_popcountll(c),j=k==1?0:r()%k; u64 q=__builtin_ia32_pdep_di(1ull<<j,c); c^=q; int p=__builtin_ctzll(q);
      u64 us=0; bool ok=true; for(int a=0;a<np;a++){u64 b=1ull<<(p+ps[a]); if(us&b)ok=false; us|=b;} if(!ok||(us&~sm))continue;
      pl[x]=p;fr[S]^=q;sm^=us;inU[x]=false; if(rec(i+1))return true; inU[x]=true;fr[S]^=q;sm^=us; if(budget<0)return false; }
    return false; }
  vector<int> old; vector<pair<int,int>> sv;
  // one move: returns true if a (possibly equal) labelling was produced; undo() restores
  bool move(int focus,int want=-1){ /* want: a place focus should get; the node now there is freed too */ U.clear(); memset(inU,0,sizeof inU); auto add=[&](int x){if(!inU[x]){inU[x]=true;U.push_back(x);}};
    int segs=1+r()%3, tot=5+r()%6; for(int g=0;g<segs;g++){ int len=max(1,(tot/segs)/2+(int)(r()%2)); int a=(g==0&&focus>=0)?max(0,T.step[focus]-(int)(r()%len)):r()%T.L; for(int i=a;i<min(T.L,a+len);i++){ if(r()%8)add(i); if(T.leafof[i]>=0&&r()%8)add(T.leafof[i]);} }
    if(focus>=0&&want>=0){add(focus);if(r()%8)for(int x=0;x<T.n;x++)if(pl[x]==want&&T.side[x]==T.side[focus])add(x);}
    int extra=r()%4; for(int e=0;e<extra;e++)add(r()%T.n);
    m=U.size(); if(!m)return false; sv.clear(); for(int x:U)sv.push_back({x,pl[x]});
    fr[0]=fr[1]=0;sm=0; for(int x:U)fr[T.side[x]]|=1ull<<pl[x]; for(int x:U)for(int y:T.adj[x])if(!inU[y]||x<y)sm|=1ull<<(pl[x]+pl[y]);
    // order: repeatedly a node with a fixed or earlier neighbour, spine before leaf at random
    vector<int>&o=old;o.clear(); bool don[128]={0}; for(int i=0;i<m;i++){ int b=-1,bs=-1; for(int x:U)if(!don[x]){int c=0;for(int y:T.adj[x])if(!inU[y]||don[y])c++; int sc=c*16+r()%16; if(sc>bs)bs=sc,b=x;} don[b]=true;o.push_back(b);} U.swap(o);
    budget=150; if(rec(0))return true; undo(); return false; }
  void undo(){ for(auto&p:sv)pl[p.first]=p.second; }
  static double viol(const Tree&T,int x,int size,int p,int q){ if(q<0)return 0; double e=0; int d=(q>>1)?p-(size-6):5-p; if(d>0)e+=0.5+0.5*d; if((p&1)!=(q&1))e+=1; return e;}
  double energy(int v,int t,int qa,int qb){ int a=abs(pl[v]-t); return (a?1+0.5*a:0)+viol(T,0,T.sz[0],pl[0],qa)+viol(T,T.L-1,T.sz[T.side[T.L-1]],pl[T.L-1],qb);}
  template<class F> bool find(int v,int t,int qa,int qb,long moves,double temp,F visit){ double e=energy(v,t,qa,qb); if(e==0)return true;
    for(long k=0;k<moves;k++){ int z=r()%4,fo=-1,wa=-1; if(z<=1&&pl[v]!=t)fo=v,wa=r()%4?t:max(0,min(T.sz[T.side[v]]-1,t+(int)(r()%5)-2)); else { int x=(z&1)?0:T.L-1,q=(z&1)?qa:qb; if(q>=0&&viol(T,x,T.sz[T.side[x]],pl[x],q)>0){fo=x; u64 M=dmask(T.sz[T.side[x]],q); int j=r()%__builtin_popcountll(M); wa=__builtin_ctzll(__builtin_ia32_pdep_di(1ull<<j,M));} }
      if(!move(fo,wa))continue; double f=energy(v,t,qa,qb); if(f<=e||r.f()<exp((e-f)/temp)){e=f;visit(pl);if(e==0)return true;}else undo(); }
    return false; }
};
