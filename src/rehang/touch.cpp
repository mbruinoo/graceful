// touch.cpp N CAP PINS : for rigid requests one jump from a non-rigid line: can the escaping jump avoid the pinned nodes
// (as old or new end of the moved arc)?  must it touch one?  can it avoid r?  How does the escape work (corner leaf or split at r)?
#include "mine.h"
int main(int c,char**v){ int n=atoi(v[1]),cap=atoi(v[2]),P=atoi(v[3]); long long one=0,av=0,ar=0,cl=0,sp=0; struct R{bool nr=false;int f=0;};
  for(int a=2;a<=n/2;a++){ Graph G; G.build(a,n-a,cap); size_t N=G.K.size(); if(!N)continue; vector<Line> L(N); vector<M> cu(N); for(size_t x=0;x<N;x++){L[x].load(a,n-a,G.K[x]);cu[x]=L[x].cuts();} unordered_map<U,R> H; int O[3]={-1,0,a},I[3]={-1,a-1,n-1};
    for(size_t x=0;x<N;x++) for(int r=0;r<n;r++) if(L[x].deg(r)<=2){ bool nr=nonrigid(L[x],r,cu[x],false); vector<pair<M,int>> E; if(!nr) for(uint32_t e=G.off[x];e<G.off[x+1];e++){ uint32_t y=G.nb[e]; if(L[y].deg(r)>2||!nonrigid(L[y],r,cu[y],false)) continue; int s=G.sm[e]; M t=1u<<L[x].c[s]|1u<<(a+s-L[x].c[s])|1u<<L[y].c[s]|1u<<(a+s-L[y].c[s]); bool k=false; for(int q=0;q<4;q++){int w=L[y].corner(q); if(w!=r&&L[y].leaf(w))k=true;} E.push_back({t,k?4:8}); }
      for(int u=0;u<3;u++)for(int w=0;w<3;w++){ if((u>0)+(w>0)!=P||O[u]==r||I[w]==r) continue; auto&z=H[reqkey(L[x],r,O[u],I[w])]; if(nr){z.nr=true;continue;} M pm=(u?1u<<O[u]:0)|(w?1u<<I[w]:0); for(auto&[t,k]:E){ z.f|=1|k; if(!(t&pm))z.f|=2; if(!(t>>r&1))z.f|=16; } } }
    for(auto&[k,z]:H) if(!z.nr&&z.f){ one++; av+=z.f>>1&1; cl+=z.f>>2&1; sp+=z.f>>3&1; ar+=z.f>>4&1; } }
  printf("n=%d pins=%d: one-jump requests %lld; some escape leaves the pinned nodes alone %.1f%%; some escape leaves r alone %.1f%%; escape by a corner leaf %.1f%%, by a split at r %.1f%%\n",n,P,one,100.0*av/one,100.0*ar/one,100.0*cl/one,100.0*sp/one); }
