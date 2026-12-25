// Chain solver: pieces st[0..nb], piece bi is B (exact block with v inside), pieces 0 and nb-1 by Statement N (or table), the others by A' (MM,CA,CB).
// Every order of heights that can be joined is tried; conditions are the exact integer ones with the parity rule. Uses block.cpp's helpers.
#pragma once
#define main main_block
#include "../three/block.cpp"
#undef main
static vector<Lay> ORD[7];
// middle piece: exact table up to T.N nodes (all pairs of places), A' above
static BS thr(const Pz&P,int i,int j,const BS&in){ if(P.nodes(i,j)>T.N) return through(P,i,j,in); Wd x=wd(P.w,i,j); const uint32_t*R=T.row(x); int NL=P.cnt(i,j,i&1); uint32_t m=0; for(size_t p=in._Find_first();p<(size_t)NL;p=in._Find_next(p)) m|=R[p]; BS o; for(;m;m&=m-1) o[__builtin_ctz(m)]=1; return o; }
static void initOrd(){ for(int nb=2;nb<=6;nb++){ int p[6]; iota(p,p+6,0); do{ Lay l; l.k=nb-2; copy(p,p+nb,l.h); if(sepm(p,0,nb-1,l)) ORD[nb].push_back(l);}while(next_permutation(p,p+nb)); } }
// st: nb+1 cut positions; returns index of an order that works, or -1
static int chainOrd(const Pz&P,const int*st,int nb,int bi,const Lay&l,const set<array<int,3>>&TR,int vs,int t){ int low=0; for(int q=0;q<nb;q++) if(q!=bi&&l.h[q]<l.h[bi]) low+=P.cnt(st[q],st[q+1],vs); int c=t-low; if(c<0||c>=P.cnt(st[bi],st[bi+1],vs)) return 0;
  int C[6]; for(int e=0;e<nb-1;e++){ int zs=(st[e+1]-1)&1,us=!zs; int Pz_=P.cnt(st[e],st[e+1],zs),Pu=P.cnt(st[e+1],st[e+2],us),oz=0,ou=0; for(int q=l.L[e];q<e;q++) if(l.lowL[e]?l.h[q]>l.h[e]:l.h[q]<l.h[e]) oz+=P.cnt(st[q],st[q+1],zs); for(int q=e+2;q<=l.Rr[e];q++) if(l.lowL[e]?l.h[q]<l.h[e+1]:l.h[q]>l.h[e+1]) ou+=P.cnt(st[q],st[q+1],us); C[e]=l.lowL[e]?Pz_-1+oz-ou:Pu-1+ou-oz; }
  BS cur=endSet(P,st[0],st[1],true); for(int q=1;q<nb;q++){ BS in; int NL=P.cnt(st[q],st[q+1],st[q]&1); for(size_t z=cur._Find_first();z<8192;z=cur._Find_next(z)){ int u=C[q-1]-(int)z; if(u>=0&&u<NL) in[u]=1; } if(in.none()) return 0; if(q==nb-1) return (in&endSet(P,st[q],st[q+1],false)).any(); if(q==bi){ BS nx; for(auto&tr:TR) if(tr[1]==c&&in[tr[0]]) nx[tr[2]]=1; cur=nx; } else cur=thr(P,st[q],st[q+1],in); if(cur.none()) return 0; } return 0; }
static bool chain(const Pz&P,const int*st,int nb,int bi,int v,int t,string&how){ const auto&TR=triples(P.w.substr(st[bi],st[bi+1]-st[bi]),v-st[bi]); if(TR.empty()) return false; for(const Lay&l:ORD[nb]) if(chainOrd(P,st,nb,bi,l,TR,v&1,t)){ how="nb"+to_string(nb)+" bi"+to_string(bi)+" order="; for(int q=0;q<nb;q++) how+=char('0'+l.h[q]); how+=" cuts"; for(int q=1;q<nb;q++) how+=" "+to_string(st[q]); return true; } return false; }
static bool nBoth(const Pz&P,int v,int t){ int L=P.w.size(); for(int side=0;side<2;side++){ int c=side?v+1:v; if(c<1||c>=L) continue; // cut before v (v first of the right piece) or after v
   BS A=endSet(P,0,c,true),B=endSet(P,c,L,false); int zs=(c-1)&1,us=!zs,Pz_=P.cnt(0,c,zs),Q=P.cnt(c,L,us); for(int low=0;low<2;low++) for(int z=0;z<Pz_;z++) if(A[z]){ int u=low?Pz_-1-z:Q-1-z; if(u<0||u>=Q||!B[u]) continue; int pz=low?z:z+P.cnt(c,L,zs), pu=low?u+P.cnt(0,c,us):u; if((side?pz:pu)==t) return true; } } return false; }
