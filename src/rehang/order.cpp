// order.cpp N CAPJ RFREE : tournament of orders.  For every rigid request (S reading; tree with at most 3 edges per node,
// r at most 2) each order "a jump must make F smaller" scores: LEN = some line has a jump to a non-rigid line, or a jump
// to a line whose tree has smaller F;  STR = some line has a jump that makes F smaller, wherever it lands.
#include "mine.h"
static const char*NM[]={"more leaves","fewer leaves","shorter longest path","longer longest path","closer to a caterpillar","smaller sum of distances","larger sum of distances","corner nodes nearer to leaves (sum of 4)","nearest corner-to-leaf distance smaller","r nearer to a leaf","the arc moves towards A's outer end","closer to caterpillar, ties: more leaves","more leaves, ties: corners nearer to leaves","corners nearer to leaves, ties: more leaves"}; const int NO=14;
struct Fv{ int f[NO]; };
static Fv feat(const Line&L,int r){ int n=L.n; int D[32][32]; for(int s=0;s<n;s++){ memset(D[s],-1,sizeof D[s]); M seen=1u<<s,fr=seen; int d=0; while(fr){ M nx=0,f=fr; while(f){int v=__builtin_ctz(f);f&=f-1;D[s][v]=d;nx|=L.ad[v];} fr=nx&~seen;seen|=fr;d++; } }
  int lv=0,dia=0,W=0,cov=0; for(int s=0;s<n;s++){ lv+=L.leaf(s); for(int t=0;t<s;t++){ W+=D[s][t]; dia=max(dia,D[s][t]); if(L.leaf(s)&&L.leaf(t)){ int c=0; for(int v=0;v<n;v++) c+=(D[s][v]+D[t][v]-D[s][t])/2<=1; cov=max(cov,c);} } } int off=n-cov;
  int cs=0,cm=99; for(int k=0;k<4;k++){int v=L.corner(k),b=99; for(int w=0;w<n;w++) if(w!=r&&L.leaf(w)) b=min(b,D[v][w]); cs+=b;cm=min(cm,b);} int rl=99; for(int w=0;w<n;w++) if(w!=r&&L.leaf(w)) rl=min(rl,D[r][w]); int pl=0; for(int s=0;s<=n-2;s++) pl+=L.c[s];
  return Fv{{-lv,lv,dia,-dia,off,W,-W,cs,cm,rl,pl,off*100-lv,-lv*1000+cs,cs*100-lv}}; }
int main(int argc,char**argv){ int n=atoi(argv[1]),cap=atoi(argv[2]),rf=atoi(argv[3]); long long tot=0,direct=0,len[NO]={0},str[NO]={0};
  for(int a=2;a<=n/2;a++){ Graph G; G.build(a,n-a,cap); size_t N=G.K.size(); if(!N) continue; vector<Line> L(N); vector<M> cu(N); vector<char> ok(N,1); for(size_t x=0;x<N;x++){L[x].load(a,n-a,G.K[x]);cu[x]=L[x].cuts(); for(int v=0;v<n;v++) if(L[x].deg(v)>3) ok[x]=0;}
    struct R{ bool nr=false,to=false; int s=0;}; unordered_map<U,R> H; int O[3]={-1,0,a},I[3]={-1,a-1,n-1};
    for(int r=0;r<n;r++){ vector<Fv> F(N); vector<char> nr(N); for(size_t x=0;x<N;x++){F[x]=feat(L[x],r); nr[x]=nonrigid(L[x],r,cu[x],false);} 
      for(size_t x=0;x<N;x++) if(ok[x]&&L[x].deg(r)<=2){ int sb=0; bool to=false; if(!nr[x]) for(uint32_t e=G.off[x];e<G.off[x+1];e++){ uint32_t y=G.nb[e]; if(!rf&&L[y].deg(r)>2) continue; if(nr[y])to=true; for(int i=0;i<NO;i++) if(F[y].f[i]<F[x].f[i]) sb|=1<<i; }
        for(int u=0;u<3;u++)for(int w=0;w<3;w++){ if(O[u]==r||I[w]==r) continue; auto&z=H[reqkey(L[x],r,O[u],I[w])]; if(nr[x])z.nr=true; z.to|=to; z.s|=sb; } } }
    for(auto&[k,z]:H) if(!z.nr){ tot++; direct+=z.to; for(int i=0;i<NO;i++){ if(z.s>>i&1)str[i]++; if(z.to||(z.s>>i&1))len[i]++; } } }
  printf("n=%d cap=%d%s: rigid requests %lld, one jump from non-rigid %lld (%.2f%%)\n",n,cap,rf?" r free":"",tot,direct,100.0*direct/tot); for(int i=0;i<NO;i++) printf("  %-44s LEN fails %lld (%.2f%%)   STR fails %lld (%.2f%%)\n",NM[i],tot-len[i],100.0*(tot-len[i])/tot,tot-str[i],100.0*(tot-str[i])/tot); }
