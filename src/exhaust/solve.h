// Searchers for one rooted tree (level sequence), root on slot 0, longest edge first.  y = -1: any graceful labelling.  y = a leaf: it must come off alone
// (every longer edge passes over y's slot, no shorter one does).
#pragma once
#include "trees.h"
#ifndef B0
#define B0 20
#endif
#ifndef R0
#define R0 60
#endif
#ifndef CB
#define CB 2000000L
#endif
#ifndef KEY
#define KEY ((ht[c]==0)*16)
#endif
struct Solver{
 int n,N,y;u32 full;int par[34],prv[34],sz[34],ht[34];bool eq[34];u32 kids[34],rem[34];int lab[34],at[34];u32 used,open_;long nodes,lim;U rng;int lo,hi;bool yd;int noise;
 u32 r32(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return (u32)(rng>>16);}
 void load(const signed char*L,int n_,int y_){n=n_;N=n-1;y=y_;full=(n==32)?~0u:((1u<<n)-1);int last[36];
  for(int i=0;i<n;i++){kids[i]=0;sz[i]=1;ht[i]=0;prv[i]=-1;eq[i]=false;par[i]=-1;if(i){int p=last[L[i]-1];par[i]=p;if(kids[p])prv[i]=31-__builtin_clz(kids[p]);kids[p]|=1u<<i;}last[(int)L[i]]=i;}
  for(int i=n-1;i>0;i--){sz[par[i]]+=sz[i];ht[par[i]]=std::max(ht[par[i]],ht[i]+1);}
  for(int i=1;i<n;i++)if(prv[i]>=0&&sz[prv[i]]==sz[i]){int a=prv[i];bool e=true;for(int j=0;j<sz[i]&&e;j++)e=L[a+j]==L[i+j];if(y>=0&&((y>=a&&y<a+sz[a])||(y>=i&&y<i+sz[i])))e=false;eq[i]=e;}
 }
 // --- growth search: the placed nodes always form a subtree that contains the root
 struct Mv{int key;signed char a,b,c;};
 bool grow(int l){
  if(!l)return true;if(--nodes<0)return false;
  Mv m[128];int k=0;
  for(int up=0;up<2;up++){u32 B=(up?open_<<l:open_>>l)&full&~used;
   for(;B;B&=B-1){int b=__builtin_ctz(B),a=up?b-l:b+l,u=at[a];int s=std::min(a,b),t=std::max(a,b);
    if(y>=0&&yd&&s<lab[y]&&lab[y]<t)continue;
    for(u32 C=rem[u];C;C&=C-1){int c=__builtin_ctz(C);if(eq[c]&&(rem[u]>>prv[c]&1))continue;
     if(y>=0&&!yd){if(c==y){if(!(lo<b&&b<hi))continue;}else if(std::max(lo,s)+1>=std::min(hi,t))continue;}
     if(k<128)m[k++]={KEY+(int)(r32()%noise),(signed char)a,(signed char)b,(signed char)c};}}}
  for(int i=1;i<k;i++){Mv x=m[i];int j=i;for(;j&&m[j-1].key<x.key;j--)m[j]=m[j-1];m[j]=x;}
  for(int i=0;i<k;i++){int a=m[i].a,b=m[i].b,c=m[i].c,u=at[a];u32 o=open_;int l0=lo,h0=hi;
   lab[c]=b;at[b]=c;used|=1u<<b;rem[u]&=~(1u<<c);if(!rem[u])open_&=~(1u<<a);if(rem[c])open_|=1u<<b;
   if(y>=0){if(c==y)yd=true;else if(!yd){lo=std::max(lo,std::min(a,b));hi=std::min(hi,std::max(a,b));}}
   if(grow(l-1))return true;
   if(c==y)yd=false;lo=l0;hi=h0;open_=o;rem[u]|=1u<<c;used&=~(1u<<b);if(nodes<0)return false;}
  return false;}
 bool tryGrow(long budget,int noise_){noise=noise_;for(int i=0;i<n;i++)rem[i]=kids[i];lab[0]=0;at[0]=0;used=1;open_=1;lo=-1;hi=n;yd=false;nodes=budget;return grow(N);}
 // --- complete search: an edge of length l may lie anywhere.  An edge whose two ends got slots from other edges is reserved for its length at once.
 u32 resv;long cnt;bool all;U bad;
 std::vector<int>nb[34];
 bool untouched(int c){for(int j=c;j<c+sz[c];j++)if(lab[j]>=0)return false;return true;}
 bool okEdge(int a,int b,int l){ // edge between slots a,b of length l, neither end y
  if(y<0)return true;int s=std::min(a,b),t=std::max(a,b);if(lab[y]>=0&&lab[par[y]]>=0){int d=abs(lab[y]-lab[par[y]]);return (s<lab[y]&&lab[y]<t)==(l>d);}return true;}
 int put(int u,int b,int l,u32&nr){ // place u on b while length l is being served: all edges to placed neighbours get reserved; longest allowed is l
  lab[u]=b;at[b]=u;used|=1u<<b;for(int w:nb[u])if(lab[w]>=0){int d=abs(lab[w]-b);if(d>l||(resv>>d&1))return 0;resv|=1u<<d;nr|=1u<<d;}
  return 1;}
 void unput(int u,u32 nr){used&=~(1u<<lab[u]);lab[u]=-1;resv&=~nr;}
 bool yok(){if(y<0||lab[y]<0||lab[par[y]]<0)return true;int d=abs(lab[y]-lab[par[y]]);for(int i=1;i<n;i++)if(i!=y&&lab[i]>=0&&lab[par[i]]>=0){int s=std::min(lab[i],lab[par[i]]),t=std::max(lab[i],lab[par[i]]);if((s<lab[y]&&lab[y]<t)!=(t-s>d))return false;}return true;}
 bool room(int l){ // every placed node needs enough free slots within reach for its unplaced neighbours
  for(int i=0;i<n;i++)if(lab[i]>=0){int need=0;for(int w:nb[i])need+=lab[w]<0;if(!need)continue;int a=lab[i];int s=std::max(0,a-l),t=std::min(N,a+l);u32 m=((t==31?~0u:(1u<<(t+1))-1)&~((1u<<s)-1))&~used;if(__builtin_popcount(m)<need)return false;}
  return true;}
 bool full_(int l){
  while(l&&(resv>>l&1))l--;
  if(!l){cnt++;return !all;}
  if(--nodes<0)return false;if(!room(l))return false;
  // one end placed
  for(int u=0;u<n;u++)if(lab[u]>=0)for(int w:nb[u])if(lab[w]<0){
   if(w>u&&eq[w]&&lab[prv[w]]<0&&untouched(prv[w])&&untouched(w))continue;
   for(int z=0;z<2;z++){int b=z?lab[u]-l:lab[u]+l;if(b<0||b>N||(used>>b&1))continue;u32 nr=0;if(put(w,b,l,nr)&&yok()&&full_(l-1))return true;unput(w,nr);if(nodes<0)return false;}}
  // both ends free
  for(int c=1;c<n;c++)if(lab[c]<0&&lab[par[c]]<0){int p=par[c];
   bool sk=false;for(int q=c;q>0&&!sk;q=par[q])if(eq[q]&&untouched(prv[q])&&untouched(q))sk=true;if(sk)continue;
   for(int s=0;s+l<=N;s++)if(!(used>>s&1)&&!(used>>(s+l)&1))for(int z=0;z<2;z++){u32 n1=0,n2=0;if(put(p,z?s:s+l,l,n1)){if(put(c,z?s+l:s,l,n2)&&yok()&&full_(l-1))return true;unput(c,n2);}unput(p,n1);if(nodes<0)return false;}}
  return false;}
 // 1 found (labels in lab), 0 none (complete), -1 budget spent.  countAll: go through everything, result in cnt
 int complete(long budget,bool countAll=false){for(int i=0;i<n;i++){nb[i].clear();if(i)nb[i].push_back(par[i]);for(u32 C=kids[i];C;C&=C-1)nb[i].push_back(__builtin_ctz(C));lab[i]=-1;}
  lab[0]=0;at[0]=0;used=1;resv=0;cnt=0;all=countAll;nodes=budget;bool r=full_(N);if(r)return 1;return nodes<0?-1:0;}
 // cheap growth tries, then the complete search, then long growth tries.  1 line found, 0 proved none, -1 open
 int solve(U seed,double&e,long&used_){rng=seed*0x9e3779b97f4a7c15ULL^0x1234567;if(!rng)rng=1;used_=0;auto G=[&](long b,int nz){bool ok=tryGrow(b,nz);used_+=b-std::max(0L,nodes);return ok;};int r=-1;
  for(int k=0;k<R0&&r<0;k++)if(G(B0*n,k<2?16:k%3==0?200:k%3==1?48:16))r=1;
  if(r<0){r=complete(CB);used_+=CB-std::max(0L,nodes);}
  for(int k=0;k<400&&r<0;k++)if(G(k<100?100*n:1000*n,k%3==0?200:k%3==1?48:16))r=1;
  if(r<0){r=complete(200*CB);used_+=200*CB-std::max(0L,nodes);}
  e+=used_;return r;}
};
