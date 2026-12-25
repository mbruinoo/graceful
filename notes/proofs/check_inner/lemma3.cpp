// Reader B, Lemma 3: t small, both sides of v long. Layout U (t <= UMAX = 13) or I, or their mirror images.   lemma3 T0 T1 GMAX SECONDS [UMAX]
// With f on side r (0 = v's side): P = (nodes of side r before v's step) - (nodes of the other side after it). The layout has room if P <= K, its mirror image (read backwards, side 1-r) if -P <= K'.
// Settled: for every class of unknown letters and every parity of the four sizes some r leaves no whole number P of the right parity with K < P < -K'.
// The long piece M is judged at its worst from the known letters only (section 5 of the text lists the cases).
#include "blk.h"
#include <omp.h>
static const int NO=-100000; static int UMAX=13;
inline int thr(int n){ return n<=38?4:26*n/100-3; }
static bool leafed(const string&s){ return s.find('0')==string::npos; }
static bool inU2(const string&w){ for(int e=0;e<2;e++){ int s=0,m=0; for(size_t i=0;i<w.size();i++) if(w[i]=='0'){ s=max(0,s+((int)(i&1)==e?1:-1)); m=max(m,s); } if(m<=2) return true; } return false; }
struct KK{ int k[2][2][2][2]; }; // [left ins][right ins][parity of X^ on side r][r]
static void room1(Tables&T,const string&w,int G,int lf,int t,KK&K,int c0){ for(auto&a:K.k)for(auto&b:a)for(auto&c:b)for(int&d:c) d=NO; int v=G; auto sd=[&](int i){ return ((i-v)&1)^lf; };
 for(int g=0;g<G;g++) for(int h=0;h<G;h++){ string b=w.substr(v-g,g+h+1); Sz S=size_(b); if(S.n()>34) continue; int vs=(g+lf)&1; const auto&B=T.block(b,g,lf); int gn[2]={0,0},hn[2]={0,0}; for(int i=v-g;i<=v+h;i++) if(i!=v){ int*x=i<v?gn:hn; x[sd(i)]++; if(w[i]=='1') x[!sd(i)]++; } int r=sd(v+h); (void)vs; string lo=back(w.substr(0,v-g)),ro=w.substr(v+h+1); bool ll=leafed(lo),rl=leafed(ro);
  auto low=[&](u64 m,int par){ for(int d=0;d<B.G;d++) if((par<0||(d&1)==par)&&(m>>(B.G-1-d)&1)) return d; return 100000; }; // least depth of f of parity par
  auto put=[&](int L,u64 m,int mr,bool exact){ for(int Ri=0;Ri<2;Ri++) for(int px=0;px<2;px++){ int d; if(!(Ri&&rl)) d=low(m,-1); else { int q=(px+gn[r]+mr)&1; d=exact?low(m,q):max(low(m,0),low(m,1)); } if(d<100000) K.k[L][Ri][px][r]=max(K.k[L][Ri][px][r],gn[r]+mr-hn[!r]-d-1); } };
  if(t<=UMAX&&t<B.V) for(int L=0;L<2;L++){ u64 m=0; for(int a=0;a<B.F;a++) if(!(L&&ll&&((B.F-1-a)&1))) m|=B.at(a,t); put(L,m,0,true); }
  for(int c=0;c<B.V&&c<t;c++){ int need=t-c; u64 A[2]={B.at(0,c),B.F>1?B.at(1,c):0}; if(!(A[0]|A[1])||c>=20) continue; int R=0,O=0; size_t k=0; while(k<lo.size()&&R<need){ int i=v-g-1-(int)k; int s=sd(i); (s?O:R)++; if(lo[k]=='1') (s?R:O)++; k++; } bool ex=R==need; int mO=ex?O:O+(need-R)/2; if(need+mO<17||min(need,mO)<7) continue; /* a stretch with r nodes on one side has at least (r-1)/2 on the other */
    string M=lo.substr(0,k); size_t z=0; while(z<M.size()&&M[z]=='0') z++; if(z==M.size()) continue; size_t p=M.find('0',z); bool fr=p!=string::npos&&(!ex||p+1<M.size()); // a bare inner step whose place is not known (the far end is not extreme)
    int mr=r?mO:need; bool exr=!r||ex; for(int L=0;L<2;L++){ bool cp=L&&ll; if(L&&!ll) cp=lo.find('0',z)==string::npos; // X' = 1..1 0 and M without a further bare step
      if(fr){ put(L,A[0]|A[1],mr,exr); continue; }
      if(!cp){ bool st=z==0&&(ex?p!=string::npos:c==c0); put(L,st?A[0]:A[0]|A[1],mr,exr); continue; } // M = 1^k 0 wants depth 0 of 0, 1
      if(z==1) continue; if(z==2){ put(L,A[1],mr,exr); continue; }                          // 0 1^k: far end even, may clash; 0 0 1^k: fine off the extreme place
      // M = 1^k: one parity of the depth at B, not known here: both must serve
      if(!A[0]||!A[1]) continue; KK s=K; put(L,A[0],mr,exr); KK a=K; K=s; put(L,A[1],mr,exr); for(int x=0;x<16;x++){ int&q=((int*)K.k)[x]; q=max(((int*)s.k)[x],min(q,((int*)a.k)[x])); } } } } }
// If the letters of M are not all known, M = 1^k 0 for at most one c (the bare step after 1^k is then the last step of M and lies on v's side): c0. Worst c0.
static void room(Tables&T,const string&w,int G,int lf,int t,KK&K){ room1(T,w,G,lf,t,K,-1); for(int c0=0;c0<min(t,20);c0++){ KK a; room1(T,w,G,lf,t,a,c0); for(int x=0;x<16;x++) ((int*)K.k)[x]=min(((int*)K.k)[x],((int*)a.k)[x]); } }
struct C{ string w; int lf; };
int main(int ac,char**av){ int T0=atoi(av[1]),T1=atoi(av[2]),GM=atoi(av[3]); double lim=atof(av[4]); if(ac>5) UMAX=atoi(av[5]); baseTables(); int bad=0; for(int t=T0;t<=T1;t++){ double t0=omp_get_wtime(); vector<C> cur; for(char m:{'0','1'}) for(int lf=0;lf<=(m=='1');lf++) cur.push_back({string(1,m),lf}); printf("t = %d:",t); for(int G=0;;G++){ vector<C> nx; bool stop=false;
   #pragma omp parallel
   { static thread_local Tables T;
   #pragma omp for schedule(dynamic,8)
   for(size_t i=0;i<cur.size();i++){ if(stop) continue; if(omp_get_wtime()-t0>lim){ stop=true; continue; } T.trim(); const C&c=cur[i]; KK a,b; room(T,c.w,G,c.lf,t,a); room(T,back(c.w),G,c.lf,t,b); bool u=inU2(c.w),open=false; 
     auto par=[&](int side,int s,int ins,int want){ if(!ins) return true; int n[2]={0,0}; for(int d=1;d<=G;d++){ int e=(d&1)^c.lf; n[e]++; if(c.w[side?G+d:G-d]=='1') n[!e]++; } (void)s; for(int j=0;j<2;j++){ int m[2]={n[0],n[1]}; for(int d=G+1;d<=G+1+j;d++){ int e=(d&1)^c.lf; m[e]++; if(d<G+1+j) m[!e]++; } if((m[0]&1)+2*(m[1]&1)==want) return true; } return false; }; // parities of the sizes that 1..1 0 beyond the known letters can give
     for(int L=0;L<2&&!open;L++) for(int R=0;R<2&&!open;R++){ if(L&&R&&u) continue; for(int x=0;x<4&&!open;x++) if(par(0,0,L,x)) for(int y=0;y<4&&!open;y++) if(par(1,0,R,y)){ bool ok=false; for(int r=0;r<2&&!ok;r++){ int px=x>>r&1,py=y>>(!r)&1; long k0=a.k[L][R][px][r],k1=b.k[R][L][py][!r]; if(k0==NO||k1==NO) continue; long P=k0+1; if((P^px^py)&1) P++; if(!(P<-k1)) ok=true; } if(!ok) open=true; } }
     if(open){
      #pragma omp critical
      nx.push_back(c); } } }
   printf(" %d:%zu",G,nx.size()); fflush(stdout); if(nx.empty()&&!stop){ printf(" CLOSED (%.0f s)\n",omp_get_wtime()-t0); break; } if(stop||G==GM){ printf(" OPEN%s e.g.",stop?" (time)":""); for(size_t i=0;i<nx.size()&&i<4;i++) printf(" %s/%d",nx[i].w.c_str(),nx[i].lf); puts(""); bad++; break; }
   vector<C> up; for(auto&c:nx) for(char p:{'0','1'}) for(char q:{'0','1'}){ string w=p+c.w+q; if(w.find("000")==string::npos) up.push_back({w,c.lf}); } cur.swap(up); } fflush(stdout); } return bad; }
