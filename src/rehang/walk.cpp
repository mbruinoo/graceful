// walk.cpp N K CAP SEED : reverse view.  Target = random tree (Pruefer code; CAP = most edges per node, others rejected) with a
// random node v.  Start = a labelling with v on 0: the star with centre v, or a random caterpillar staircase (each next
// length is hung on one of the two ends of the arc before).  Greedy: go to the best neighbour while the misfit to the target falls.
// Misfit = size-weighted number of rooted branches (seen from v) that do not match.  Look 1 = one move; look 2 = when stuck,
// all pairs of moves; "sideways" = look 1 but equal misfit allowed, 400 moves in all.  Success = labelling of the target, checked.
#include "mine.h"
#include <random>
#include <omp.h>
struct W{ int n; int p[32]; M ad[32]; void set(){ memset(ad,0,sizeof ad); for(int d=1;d<n;d++){ad[p[d]]|=1u<<(p[d]+d);ad[p[d]+d]|=1u<<p[d];} } };
typedef vector<pair<U,int>> Br; static pair<U,int> br(const M*ad,int v,int q,Br&o){ U h=0x55;int s=1; M m=ad[v]; while(m){int w=__builtin_ctz(m);m&=m-1; if(w!=q){auto r=br(ad,w,v,o);h+=mixh(r.first);s+=r.second;} } h=mixh(h); o.push_back({h,s}); return {h,s}; }
static int misfit(const M*ad,const Br&T,Br&o){ o.clear(); br(ad,0,-1,o); sort(o.begin(),o.end()); int m=0; size_t i=0,j=0; while(i<o.size()||j<T.size()){ if(j==T.size()||(i<o.size()&&o[i]<T[j]))m+=o[i++].second; else if(i==o.size()||T[j]<o[i])m+=T[j++].second; else i++,j++; } return m; }
struct Mv{int d,i;}; static void moves(const W&w,vector<Mv>&O){ O.clear(); for(int d=1;d<w.n;d++){ int a=w.p[d]; M X=1u<<a,fr=w.ad[a]&~(1u<<(a+d)); while(fr){X|=fr;M nx=0;while(fr){int v=__builtin_ctz(fr);fr&=fr-1;nx|=w.ad[v];}fr=nx&~X;} for(int i=0;i+d<w.n;i++)if(i!=a&&((X>>i)&1)!=((X>>(i+d))&1))O.push_back({d,i}); } }
static void go(W&w,Mv m){ int a=w.p[m.d]; w.ad[a]^=1u<<(a+m.d);w.ad[a+m.d]^=1u<<a; w.p[m.d]=m.i; w.ad[m.i]^=1u<<(m.i+m.d);w.ad[m.i+m.d]^=1u<<m.i; }
static bool run(W w,const Br&T,int mode,mt19937&g){ Br o; vector<Mv> A,B; int cur=misfit(w.ad,T,o); for(int st=0;cur&&st<400;st++){ moves(w,A); shuffle(A.begin(),A.end(),g); int b=1<<30;Mv bm{0,0}; for(auto m:A){int a=w.p[m.d];go(w,m);int f=misfit(w.ad,T,o);go(w,{m.d,a});if(f<b){b=f;bm=m;}} if(b<cur||(mode==3&&b==cur)){go(w,bm);cur=b;continue;} if(mode==3){ // sideways: nothing equal or better: stuck
        return false;} if(mode==1)return false; Mv b2{0,0}; b=cur; for(auto m:A){int a=w.p[m.d];go(w,m);moves(w,B);for(auto z:B){int e=w.p[z.d];go(w,z);int f=misfit(w.ad,T,o);go(w,{z.d,e});if(f<b){b=f;bm=m;b2=z;}}go(w,{m.d,a});} if(b>=cur)return false; go(w,bm);go(w,b2);cur=b; } if(cur)return false;
  M s=0; for(int d=1;d<w.n;d++){int i=w.p[d];if(i<0||i+d>=w.n)abort();} M X=1,f=1;while(f){M nx=0;while(f){int v=__builtin_ctz(f);f&=f-1;nx|=w.ad[v];}f=nx&~X;X|=f;} if(X!=(w.n==32?~0u:(1u<<w.n)-1))abort(); (void)s; return true; }
int main(int c,char**v){ int n=atoi(v[1]),K=atoi(v[2]),cap=atoi(v[3]),sd=atoi(v[4]); int one[4][2]={{0}},ten[4][2]={{0}},caterp=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:one,ten,caterp)
  for(int k=0;k<K;k++){ mt19937 g(sd*100003+k); vector<vector<int>> ad; while(true){ vector<int> P(n-2),deg(n,1); for(int&x:P){x=g()%n;deg[x]++;} if(*max_element(deg.begin(),deg.end())>cap)continue; ad.assign(n,{}); for(int x:P){int l=0;while(deg[l]!=1)l++;ad[l].push_back(x);ad[x].push_back(l);deg[l]--;deg[x]--;} vector<int> e;for(int i=0;i<n;i++)if(deg[i]==1)e.push_back(i);ad[e[0]].push_back(e[1]);ad[e[1]].push_back(e[0]);break;}
    // random labels are exchangeable, so node 0 is a random v
    M m[32]={0}; for(int i=0;i<n;i++)for(int w:ad[i])m[i]|=1u<<w; Br T; br(m,0,-1,T); sort(T.begin(),T.end()); { bool cat=true; for(int i=0;i<n;i++)if(ad[i].size()>1){int q=0;for(int w:ad[i])q+=ad[w].size()>1;if(q>2)cat=false;} caterp+=cat; }
    for(int mode=1;mode<=3;mode++){ W s; s.n=n; for(int d=1;d<n;d++)s.p[d]=0; s.set(); one[mode][0]+=run(s,T,mode,g); int hit=0; int tr=mode==2?5:10; for(int t=0;t<tr;t++){ int lo=0,hi=n-1; s.p[n-1]=0; for(int d=n-2;d>=1;d--){ if(g()&1)lo++;else hi--; s.p[d]=lo; } s.set(); bool r=run(s,T,mode,g); if(!t)one[mode][1]+=r; hit|=r; if(hit&&t)break; } ten[mode][1]+=hit; } }
  const char*NMM[]={"","look 1","look 2","sideways"}; printf("n=%d cap=%d targets %d (caterpillars %d):",n,cap,K,caterp); for(int m=1;m<=3;m++)printf("  %s: star %.1f%%, one caterpillar %.1f%%, any of %d caterpillars %.1f%%;",NMM[m],100.0*one[m][0]/K,100.0*one[m][1]/K,m==2?5:10,100.0*ten[m][1]/K); puts(""); }
