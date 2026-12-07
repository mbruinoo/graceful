// Own exhaustive top-block search, from the definition.
// usage: tb m mode l1 l2 ... lk   (mode 0: count only/early stop at first; 1: count all; 2: print all blocks)
// Edges processed by decreasing length L = m+N .. m+1; each length used exactly once:
//  - open a new leg (first edge, rank L-m) or extend an opened leg's tip by +-L.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; struct U{ unsigned __int128 a=0,b=0; };
static inline bool tst(const U&u,int r){ r-=1; return r<128? (u.a>>r)&1 : (u.b>>(r-128))&1; }
static inline U st(U u,int r){ r-=1; if(r<128) u.a|=((unsigned __int128)1<<r); else u.b|=((unsigned __int128)1<<(r-128)); return u; }
int m, K, N; vector<int> len;
int mode;
long long nblocks=0, nodes=0;
struct Leg{ int rem; int tip; vector<int> path; bool open; };
vector<Leg> legs;
unordered_set<u64> dead;
static u64 H(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; x*=0xc4ceb9d1e75b8ce5ULL; x^=x>>33; return x;}
u64 key(int L, U used){
  // canonical: sort opened legs by (len,tip,rem); unopened by len
  vector<array<int,3>> v;
  for(auto&g:legs) v.push_back({g.open?g.rem:-1-0, g.open?g.tip:0, 0});
  // include leg length class for unopened: use rem=-len
  for(size_t i=0;i<legs.size();i++) if(!legs[i].open) v[i]={-len[i],0,0};
  // legs are distinguishable only by remaining & tip; sort
  sort(v.begin(),v.end());
  u64 h=H((u64)used.a*1315423911ULL+(u64)(used.a>>64)*99991ULL+(u64)used.b*7777ULL+(u64)(used.b>>64)*13331ULL+L);
  for(auto&a:v){ h=H(h^(u64)(a[0]+1000)); h=H(h^(u64)a[1]*7919ULL); }
  return h;
}
bool found=false;
void rec(int L,U used,int openedcount){
  nodes++;
  if(L==m){ // all lengths done
    for(auto&g:legs) if(!g.open||g.rem) return;
    nblocks++; found=true;
    if(mode==2){ for(size_t i=0;i<legs.size();i++){ printf("%d:",(int)legs[i].path.size()); for(int x:legs[i].path) printf(" %d",x); printf(" | ");} printf("\n"); }
    return;
  }
  if(mode==0 && found) return;
  u64 k=0; bool usememo = (mode!=2);
  long long before=nblocks;
  if(usememo){ k=key(L,used); if(dead.count(k)) return; }
  // open
  set<int> triedLen;
  for(size_t i=0;i<legs.size();i++){
    Leg&g=legs[i];
    if(!g.open){
      if(triedLen.count(len[i])) continue; triedLen.insert(len[i]);
      int r=L-m; if(r<1||r>N||tst(used,r)) continue;
      g.open=true; g.tip=r; g.rem=len[i]-1; g.path.push_back(r);
      rec(L-1,st(used,r),openedcount+1);
      g.path.pop_back(); g.open=false;
      if(mode==0&&found) return;
    } else if(g.rem>0){
      for(int sgn=-1;sgn<=1;sgn+=2){
        int r=g.tip+sgn*L; if(r<1||r>N||tst(used,r)) continue;
        int ot=g.tip; g.tip=r; g.rem--; g.path.push_back(r);
        rec(L-1,st(used,r),openedcount);
        g.path.pop_back(); g.rem++; g.tip=ot;
        if(mode==0&&found) return;
      }
    }
  }
  if(usememo && nblocks==before) dead.insert(k);
}
int main(int argc,char**argv){
  m=atoi(argv[1]); mode=atoi(argv[2]); for(int i=3;i<argc;i++) len.push_back(atoi(argv[i]));
  K=len.size(); N=0; for(int x:len) N+=x;
  if(N>255){fprintf(stderr,"N too large\n");return 1;}
  legs.assign(K,Leg{0,0,{},false});
  rec(m+N,U(),0);
  printf("m=%d N=%d blocks=%lld nodes=%lld dead=%zu\n",m,N,nblocks,nodes,dead.size());
}
