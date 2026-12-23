// dist.cpp N CAP SAMPLE : for every request (r on place t, at most one pin per end) whose lines are all rigid: how many
// jumps from its nearest line to a line that is not rigid (r and the pinned places stay put; r keeps at most 2 edges).
// Two readings of "not rigid": S = corner leaf other than r, or clean split at r;  A = corner leaf or any clean split.
#include "mine.h"
int main(int argc,char**argv){ int n=atoi(argv[1]),cap=atoi(argv[2]); U smp=argc>3?atoll(argv[3]):1; 
  for(int any=0;any<2;any++){ long long LD[12]={0},RD[4][12]={{0}},RT[4]={0},ALL1[4]={0}; long long states=0;
   for(int a=2;a<=n/2;a++){ Graph G; G.build(a,n-a,cap); size_t N=G.K.size(); if(!N) continue; struct R{uint8_t mn=99,mx=0;uint8_t k=0;}; unordered_map<U,R> H; vector<M> cu(N); for(size_t x=0;x<N;x++){Line L;L.load(a,n-a,G.K[x]);cu[x]=L.cuts();}
    for(int r=0;r<n;r++){ vector<uint8_t> D(N,255); vector<uint32_t> q; for(size_t x=0;x<N;x++){ Line L; L.load(a,n-a,G.K[x]); if(L.deg(r)>2){D[x]=254;continue;} if(nonrigid(L,r,cu[x],any)){D[x]=0;q.push_back(x);} }
      for(size_t h=0;h<q.size();h++){ uint32_t x=q[h]; for(uint32_t e=G.off[x];e<G.off[x+1];e++) if(D[G.nb[e]]==255){D[G.nb[e]]=D[x]+1;q.push_back(G.nb[e]);} }
      for(size_t x=0;x<N;x++) if(D[x]!=254){ states++; int d=min<int>(D[x],11); LD[d]++; Line L; L.load(a,n-a,G.K[x]); int O[3]={-1,0,a},I[3]={-1,a-1,n-1}; for(int u=0;u<3;u++)for(int w=0;w<3;w++){ if(O[u]==r||I[w]==r) continue; U k=reqkey(L,r,O[u],I[w]); if(k%smp) continue; auto&z=H[k]; z.mn=min<uint8_t>(z.mn,d); z.mx=max<uint8_t>(z.mx,d); z.k=(u>0)+(w>0);} } }
    for(auto&[k,z]:H){ RT[z.k]++; RD[z.k][min<int>(z.mn,11)]++; if(z.mn==1&&z.mx==1) ALL1[z.k]++; } }
   printf("n=%d cap=%d %s  (line,r) by distance:",n,cap,any?"A(any split)":"S(split at r)"); for(int d=0;d<12;d++) if(LD[d]) printf(" %d:%lld",d,LD[d]); puts("");
   for(int k=0;k<3;k++){ printf("    requests with %d pins: %lld  nearest:",k,RT[k]); for(int d=0;d<12;d++) if(RD[k][d]) printf(" %d:%lld(%.2f%%)",d,RD[k][d],100.0*RD[k][d]/RT[k]); puts(""); } } }
