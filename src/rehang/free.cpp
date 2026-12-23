// free.cpp N CAP : the census without the gap condition.  All graceful labellings (labels 0..N-1) of all trees with at most
// CAP edges per node; v = the node on label 0.  A move takes the edge of one length to another position of that length and gives
// a tree; labels stay on their nodes, so v stays on 0 by itself.  Prints: components and diameter; for every (tree, v) the
// moves from its nearest labelling to the family (caterpillar, any v; or spider with v at the centre); 14 orders; the way back.
#include "mine.h"
#include <omp.h>
static int n,cap; struct Lab:Line{ int p[32]; void get(U k){ a=0;b=0;Line::n=::n; memset(ad,0,sizeof ad); for(int d=1;d<::n;d++){ p[d]=(k>>(4*(d-1)))&15; ad[p[d]]|=1u<<(p[d]+d); ad[p[d]+d]|=1u<<p[d]; } } };
static vector<U> K; static int dg[32],cd[32];
static void en(int d,U k){ if(!d){K.push_back(k);return;} for(int i=0;i+d<n;i++){ int x=cd[i],y=cd[i+d]; if(x==y||dg[i]>=cap||dg[i+d]>=cap)continue; int sv[32]; memcpy(sv,cd,sizeof sv); for(int v=0;v<n;v++)if(cd[v]==y)cd[v]=x; dg[i]++;dg[i+d]++; en(d-1,k|((U)i<<(4*(d-1)))); dg[i]--;dg[i+d]--; memcpy(cd,sv,sizeof sv);} }
static bool family(const Lab&L){ int big=0; M in=0; for(int v=0;v<n;v++) if(!L.leaf(v)) in|=1u<<v; bool cat=true,sp=true; for(int v=0;v<n;v++){ if(!L.leaf(v)&&__builtin_popcount(L.ad[v]&in)>2)cat=false; if(v&&L.deg(v)>2)sp=false; } (void)big; return cat||sp; }
static const char*NM[]={"more leaves","fewer leaves","shorter longest path","longer longest path","closer to a caterpillar","smaller sum of distances","larger sum of distances","end nodes nearer to leaves (sum of 2)","nearest end-to-leaf distance smaller","v nearer to a leaf","the arc moves towards label 0","closer to caterpillar, ties: more leaves","more leaves, ties: ends nearer to leaves","ends nearer to leaves, ties: more leaves"}; const int NO=14; struct Fv{int f[NO];};
static Fv feat(const Lab&L){ int D[16][16]; for(int s=0;s<n;s++){ M seen=1u<<s,fr=seen; int d=0; while(fr){ M nx=0,f=fr; while(f){int v=__builtin_ctz(f);f&=f-1;D[s][v]=d;nx|=L.ad[v];} fr=nx&~seen;seen|=fr;d++; } }
  int lv=0,dia=0,W=0,cov=0,pl=0; for(int s=0;s<n;s++){ lv+=L.leaf(s); for(int t=0;t<s;t++){ W+=D[s][t];dia=max(dia,D[s][t]); if(L.leaf(s)&&L.leaf(t)){int c=0;for(int v=0;v<n;v++)c+=(D[s][v]+D[t][v]-D[s][t])/2<=1;cov=max(cov,c);} } } int off=n-cov,e[2]={99,99}; for(int k=0;k<2;k++)for(int w=1;w<n;w++)if(L.leaf(w))e[k]=min(e[k],D[k?n-1:0][w]); for(int d=1;d<n;d++)pl+=L.p[d]; int cs=e[0]+e[1],cm=min(e[0],e[1]);
  return Fv{{-lv,lv,dia,-dia,off,W,-W,cs,cm,e[0],pl,off*100-lv,-lv*1000+cs,cs*100-lv}}; }
int main(int c,char**v){ n=atoi(v[1]);cap=atoi(v[2]); for(int i=0;i<n;i++)cd[i]=i; en(n-1,0); sort(K.begin(),K.end()); size_t N=K.size(); vector<vector<uint32_t>> nb(N); vector<U> key(N); vector<Fv> F(N); vector<char> fam(N);
  #pragma omp parallel for schedule(dynamic,512)
  for(size_t x=0;x<N;x++){ Lab L; L.get(K[x]); int mk[32]={0}; key[x]=tkey(L,0,-1,mk); F[x]=feat(L); fam[x]=family(L); for(int d=1;d<n;d++){ int a=L.p[d]; M X=L.comp(a,a+d); for(int i=0;i+d<n;i++) if(i!=a&&((X>>i)&1)!=((X>>(i+d))&1)){ U k=(K[x]&~(15ull<<(4*(d-1))))|((U)i<<(4*(d-1))); auto it=lower_bound(K.begin(),K.end(),k); if(it!=K.end()&&*it==k) nb[x].push_back(it-K.begin()); } } }
  vector<int> C(N,-1); vector<size_t> sz; vector<uint32_t> q,big; for(size_t s=0;s<N;s++) if(C[s]<0){ q={(uint32_t)s};C[s]=sz.size(); for(size_t h=0;h<q.size();h++)for(uint32_t y:nb[q[h]])if(C[y]<0){C[y]=sz.size();q.push_back(y);} sz.push_back(q.size()); if(q.size()>big.size())big=q; }
  size_t frozen=0; for(auto&z:nb)frozen+=z.empty(); auto ecc=[&](uint32_t s,uint32_t&far){ vector<uint8_t> D(N,255); vector<uint32_t> Q={s}; D[s]=0; for(size_t h=0;h<Q.size();h++)for(uint32_t y:nb[Q[h]])if(D[y]==255){D[y]=D[Q[h]]+1;Q.push_back(y);} far=Q.back(); return (int)D[far]; };
  int dia=0; bool ex=big.size()<=30000; if(ex){
    #pragma omp parallel for schedule(dynamic,16) reduction(max:dia)
    for(size_t i=0;i<big.size();i++){uint32_t f;dia=max(dia,ecc(big[i],f));} } else { uint32_t s=big[0],f; for(int i=0;i<10;i++){dia=max(dia,ecc(s,f)); s=i%3==2?big[(i*7919ull*104729)%big.size()]:f;} }
  printf("n=%d cap=%d: labellings %zu, components %zu, largest %zu (%.4f%%), with no move %zu, diameter %s%d\n",n,cap,N,sz.size(),big.size(),100.0*big.size()/N,frozen,ex?"":">= ",dia);
  vector<uint8_t> D(N,255); q.clear(); for(size_t x=0;x<N;x++)if(fam[x]){D[x]=0;q.push_back(x);} for(size_t h=0;h<q.size();h++)for(uint32_t y:nb[q[h]])if(D[y]==255){D[y]=D[q[h]]+1;q.push_back(y);}
  struct R{int mn=255;int s=0;bool fam=false;vector<uint32_t> m;}; unordered_map<U,R> H; for(size_t x=0;x<N;x++){ auto&z=H[key[x]]; z.mn=min<int>(z.mn,D[x]); z.fam|=fam[x]; z.m.push_back(x); for(uint32_t y:nb[x])for(int i=0;i<NO;i++)if(F[y].f[i]<F[x].f[i])z.s|=1<<i; }
  map<int,long long> h; long long out=0,len[NO]={0},str[NO]={0}; for(auto&[k,z]:H){h[z.mn]++; if(!z.fam){out++; for(int i=0;i<NO;i++){str[i]+=!(z.s>>i&1);len[i]+=z.mn!=1&&!(z.s>>i&1);} } }
  printf("  (tree,v) pairs %zu, outside the family %lld; moves to the family:",H.size(),out); for(auto&[a,b]:h)printf(" %s%d:%lld",a==255?"never ":"",a,b); puts("");
  { long long of=0,bad[NO]={0}; for(size_t x=0;x<N;x++) if(!fam[x]){ of++; int m=0; for(uint32_t y:nb[x])for(int i=0;i<NO;i++)if(F[y].f[i]<F[x].f[i])m|=1<<i; for(int i=0;i<NO;i++)bad[i]+=!(m>>i&1); } printf("  single labellings outside the family %lld; with no downhill move, by order 1..14:",of); for(int i=0;i<NO;i++)printf(" %lld",bad[i]); puts(""); }
  if(out){ printf("  orders, pairs with neither a direct escape nor a downhill move / with no downhill move:\n"); for(int i=0;i<NO;i++)printf("    %-42s %lld (%.2f%%) / %lld (%.2f%%)\n",NM[i],len[i],100.0*len[i]/out,str[i],100.0*str[i]/out);
    // way back: best T2 one move nearer to the family (min distance smaller), share of T2's labellings with a move to T
    double sm=0,sm10=0;long long k=0,k10=0,all=0,all10=0; vector<R*> P; vector<U> PK; for(auto&[kk,z]:H)if(!z.fam&&z.mn<255){P.push_back(&z);PK.push_back(kk);} const auto&HC=H;
    #pragma omp parallel for schedule(dynamic,64) reduction(+:sm,sm10,k,k10,all,all10)
    for(size_t i=0;i<P.size();i++){ unordered_map<U,vector<uint32_t>> S; for(uint32_t x:P[i]->m)for(uint32_t y:nb[x])if(HC.at(key[y]).mn<P[i]->mn)S[key[y]].push_back(y); double b=0,b10=0;bool t=false; for(auto&[u,w]:S){ sort(w.begin(),w.end()); size_t m=unique(w.begin(),w.end())-w.begin(),T=HC.at(u).m.size(); double f=double(m)/T; b=max(b,f); if(T>=10){t=true;b10=max(b10,f);} } if(!S.empty()){k++;sm+=b;all+=b>=1;} if(t){k10++;sm10+=b10;all10+=b10>=1;} }
    printf("  way back: pairs %lld, mean best share %.3f, always %lld; T2 with 10 or more labellings: pairs %lld, mean %.3f, always %lld\n",k,sm/max(1LL,k),all,k10,sm10/max(1LL,k10),all10); } }
