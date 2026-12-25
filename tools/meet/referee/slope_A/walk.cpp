// Kind A at 43..84 nodes: list every demand (w,p,q), p<=1, q>=mu(n), that is not met by ONE cut into pieces known
// before: pieces to 42 nodes by the tables; larger ones by A' itself (smaller size, both ends, both ways up).
// Meeting in the middle: words are read from both ends to half of the nodes. While one part is unread, a cut counts
// only if it works for EVERY "safe" unread part of that size, sides and end letters (safe: a bare step among
// steps 3..L-2, so never excluded). Unsafe parts (at most 16 shapes a size) are joined on and tested one by one.
// usage: walk TABLE N1 N2 OUT     prints per size: candidates tested one by one, demands left
#include "ref.h"
static Tab T;
typedef unsigned __int128 Rm;                        // a set of places of one side (at most 128; asserted), never of sums
inline int low(Rm x){ u64 a=(u64)x; return a?__builtin_ctzll(a):64+__builtin_ctzll((u64)(x>>64)); }
inline int pop(Rm x){ return __builtin_popcountll((u64)x)+__builtin_popcountll((u64)(x>>64)); }
static const Rm ONE=1;
// The threshold used and proved size by size: mu, or something lower at some sizes (env LOW="a:b,c:d": q>=a up to b nodes, ...)
static vector<pair<int,int>> LOW; static int nu(int m){ int t=mu(m); for(auto&[a,b]:LOW) if(m<=b) t=min(t,a); return t; }
static void readlow(){ if(const char*e=getenv("LOW")){ stringstream f(e); string x; while(getline(f,x,',')){ int a,b; CHECK(sscanf(x.c_str(),"%d:%d",&a,&b)==2); LOW.push_back({a,b}); } } }
struct Key{int m,A,par,u,e; bool operator<(const Key&o)const{return tie(m,A,par,u,e)<tie(o.m,o.A,o.par,o.u,o.e);} };
struct Kt{ bool any=false; vector<Rm> r; };        // r[d] : last places t every safe word of the type has with first place d
static vector<Kt> KT;                                // index m,A,par,u,e
inline int kid(int m,int A,int par,int u,int e){ return ((((m*128+A)*2+par)*2+u)*2+e); }
static vector<vector<W>> UN;                         // unsafe words by kid
static bool safe(const W&w){ for(int i=2;i+2<(int)w.size();i++) if(!w[i]) return true; return false; }
static bool no000(const W&w){ int z=0; for(auto c:w){ z=c?0:z+1; if(z==3) return false; } return true; }
static bool strip(int m,int A,int B,int a,int b){ int t=nu(m); // place a of A at one end, b of B at the other end
  return (a<=1&&b>=t)||(b<=1&&a>=t)||(a>=A-2&&B-1-b>=t)||(b>=B-2&&A-1-a>=t); }
static void build(int NM){ KT.assign(kid(NM+1,0,0,0,0),{}); UN.assign(KT.size(),{});
  #pragma omp parallel for schedule(dynamic,1)
  for(int m=min(NT,NM);m>=1;m--) for(u64 k=0;k<T.cnt[m][0];k++){ W w=T.unrank(m,k); if(!safe(w)) continue; Sz s=sizes(w); int G=(s.L&1)?s.A:s.B; Kt&t=KT[kid(m,s.A,s.L&1,w[0],w.back())]; const u32*M=T.row(m,k);
    if(!t.any){ t.any=true; t.r.assign(s.A,(ONE<<G)-1); } for(int a=0;a<s.A;a++) t.r[a]&=M[a]; }
  for(int m=NT+1;m<=NM;m++) for(int A=(m-1)/3;A<=(2*m+1)/3;A++) for(int par=0;par<2;par++){ int B=m-A,G=par?A:B; CHECK(A<=120&&B<=120); Kt t; t.any=true; t.r.assign(A,0); for(int a=0;a<A;a++) for(int b=0;b<G;b++) if(strip(m,A,G,a,b)) t.r[a]|=ONE<<b;
    for(int u=0;u<2;u++) for(int e=0;e<2;e++) KT[kid(m,A,par,u,e)]=t; }
  vector<W> two={{0,0},{0,1},{1,0},{1,1}}; for(int m=1;m<=NM;m++){ set<W> S; for(int L=1;L<=5;L++) for(int b=0;b<1<<L;b++){ W w; for(int i=0;i<L;i++) w.push_back(b>>i&1); if(L<=4) S.insert(w); }
      for(auto&a:two) for(auto&b:two) for(int j=1;2*j<=m;j++){ W w=a; w.insert(w.end(),j,1); w.insert(w.end(),b.begin(),b.end()); S.insert(w); }
      for(auto&w:S) if(no000(w)&&sizes(w).n==m){ Sz s=sizes(w); UN[kid(m,s.A,s.L&1,w[0],w.back())].push_back(w); } } }
// one word, all cuts, exact: returns the q of the mask that stay open
static bool known(const W&w,const Sz&s,int G,int a,int b){ return strip(s.n,s.A,G,a,b)&&!((s.L&1)&&a==b)&&allowed(w,a,b); }
static Rm test(const W&w,int p,Rm live){ Sz s=sizes(w); int gs=(s.L-1)&1; for(Rm l=live;l;l&=l-1){ int q=low(l); if(!allowed(w,p,q)) live&=~(ONE<<q); }
  int a[2]={0,0}; for(int i=1;i<s.L&&live;i++){ a[(i-1)&1]++; a[!((i-1)&1)]+=w[i-1]; int nx=a[0]+a[1],ny=s.n-nx,P=a[(i-1)&1],Q=(i&1?s.B:s.A)-a[i&1],Gx=a[gs],Gy=(gs?s.B:s.A)-Gx; if(p>=a[0]) continue;
    Rm X=0; const u32*Y=0; W y; Sz sy; if(nx<=NT) X=T.get(w.data(),i,nx)[p]; else { W x(w.begin(),w.begin()+i); Sz sx=sizes(x); for(int b=0;b<P;b++) if(known(x,sx,P,p,b)) X|=ONE<<b; }
    if(ny<=NT) Y=T.get(w.data()+i,s.L-i,ny); else { y.assign(w.begin()+i,w.end()); sy=sizes(y); }
    for(;X;X&=X-1){ int d=P-1-low(X); if(d>=Q) continue; if(Y) live&=~((Rm)Y[d]<<Gx); else for(int t=0;t<Gy;t++) if((live>>(t+Gx)&1)&&known(y,sy,Gy,d,t)) live&=~(ONE<<(t+Gx)); } }
  return live; }
struct Surv{ W x; int m,s0,par; Rm live; };
struct Job{ int n,A,par,a0,e,p; };
static int HALF=getenv("HALF")?atoi(getenv("HALF")):999; // where the two readings meet
struct Run{ Job j; int tot[2],gs,h; vector<Surv> F; long cand=0,nodes=0; vector<tuple<string,int,int>> left; W w; unordered_map<string,Rm> done;
  void one(const W&v,Rm q){ string k=str(v); Rm&o=done[k]; q&=~o; if(!q) return; o|=q; cand++; for(Rm l=test(v,j.p,q);l;l&=l-1) left.push_back({k,j.p,low(l)}); }
  void fwd(int s0,int s1,int z,Rm live){ nodes++; int i=w.size(),m=s0+s1; if(i&&m>=h){ F.push_back({w,m,s0,i&1,live}); return; }
    Rm Xp=0; int s[2]={s0,s1}; if(i&&j.p<s0){ if(m<=NT) Xp=T.get(w.data(),i,m)[j.p]; else { Sz sx=sizes(w); int P=s[(i-1)&1]; for(int b=0;b<P;b++) if(known(w,sx,P,j.p,b)) Xp|=ONE<<b; } }
    for(int u=0;u<2;u++){ if(!i&&u!=j.a0) continue; if(!u&&z==2) continue; Rm nl=live; 
      if(i){ int my=j.n-m, Q=tot[i&1]-s[i&1], R=tot[!(i&1)]-s[!(i&1)]; if(Q<1||R<0||R<u) continue; int P=s[(i-1)&1],Gx=s[gs]; int id=kid(my,Q,j.par^(i&1),u,j.e); const Kt&K=KT[id]; Rm sol=0;
        if(K.any){ if(j.p<s0) for(Rm r=Xp;r;r&=r-1){ int d=P-1-low(r); if(d<Q) sol|=K.r[d]<<Gx; } } else sol=~(Rm)0;
        sol&=live; if(sol){ nl=live&~sol; for(auto&y:UN[id]){ W v=w; v.insert(v.end(),y.begin(),y.end()); if(no000(v)) one(v,sol); } }
        if(!nl) continue; }
      int t[2]={s0,s1}; t[i&1]++; t[!(i&1)]+=u; w.push_back(u); fwd(t[0],t[1],u?0:z+1,nl); w.pop_back(); } }
  // backwards: w holds the suffix reversed; b[0],b[1] nodes of the suffix on sides 0,1
  void bwd(int b0,int b1,int z,Rm live,const map<tuple<int,int,int>,vector<int>>&by){ nodes++; int len=w.size(),my=b0+b1; int b[2]={b0,b1};
    if(len){ int i=(gs-(len-1))&1; // side of first step of the suffix
      auto it=by.find({j.n-my,tot[0]-b0,i}); if(it!=by.end()){ W y(w.rbegin(),w.rend()); for(int f:it->second){ Rm q=F[f].live&live; if(!q) continue; W v=F[f].x; v.insert(v.end(),y.begin(),y.end()); if(no000(v)) one(v,q); } }
      if(my>=j.n-h) return; }
    vector<Rm> Y; W y; int us=0; if(len){ y.assign(w.rbegin(),w.rend()); us=(gs-(len-1))&1; Y.assign(b[us],0); if(my<=NT){ const u32*t=T.get(y.data(),len,my); for(int d=0;d<b[us];d++) Y[d]=t[d]; } else { Sz sy=sizes(y); for(int d=0;d<b[us];d++) for(int t=0;t<b[gs];t++) if(known(y,sy,b[gs],d,t)) Y[d]|=ONE<<t; } }
    for(int c=0;c<2;c++){ if(!len&&c!=j.e) continue; if(!c&&z==2) continue; Rm nl=live; int side=(gs-len)&1; if(tot[side]-b[side]<1||tot[!side]-b[!side]<c) continue;
      if(len){ int mx=j.n-my,A=tot[0]-b0; if(A<1) continue; int P=tot[side]-b[side],Q=b[us],Gx=tot[gs]-b[gs]; int id=kid(mx,A,!side,j.a0,c); const Kt&K=KT[id]; Rm sol=0; // x ends on 'side': odd length iff side 0
        if(K.any){ if(j.p<(int)K.r.size()) for(Rm r=K.r[j.p];r;r&=r-1){ int d=P-1-low(r); if(d<Q) sol|=(Rm)Y[d]<<Gx; } } else sol=~(Rm)0;
        sol&=live; if(sol){ nl=live&~sol; for(auto&x:UN[id]){ W v=x; v.insert(v.end(),y.begin(),y.end()); if(no000(v)) one(v,sol); } }
        if(!nl) continue; }
      int t[2]={b0,b1}; t[side]++; t[!side]+=c; w.push_back(c); bwd(t[0],t[1],c?0:z+1,nl,by); w.pop_back(); } }
  void go(){ tot[0]=j.A; tot[1]=j.n-j.A; gs=j.par?0:1; h=min(j.n/2,HALF); int G=tot[gs]; Rm live=0; for(int q=nu(j.n);q<G;q++) live|=ONE<<q; if(!live) return;
    fwd(0,0,0,live); if(F.empty()) return; map<tuple<int,int,int>,vector<int>> by; Rm un=0; for(size_t f=0;f<F.size();f++){ by[{F[f].m,F[f].s0,F[f].par}].push_back(f); un|=F[f].live; }
    w.clear(); bwd(0,0,0,un,by); }
};
int main(int c,char**v){ setvbuf(stdout,0,_IOLBF,0); int n1=atoi(v[2]),n2=atoi(v[3]); if(getenv("CA")) CA=atoi(getenv("CA")); readlow(); T.load(v[1],NT); double t0=omp_get_wtime(); build(n2); fprintf(stderr,"types %.0fs\n",omp_get_wtime()-t0); FILE*o=fopen(v[4],"w");
  if(getenv("ENUM")){ // plain enumeration of every word, to compare with the walk (or RND random words a size)
    long R=getenv("RND")?atol(getenv("RND")):0; for(int n=n1;n<=n2;n++){ CHECK(n<=150); vector<array<u64,3>> ct(n+1); for(int r=0;r<=n;r++) for(int z=0;z<3;z++) ct[r][z]=r==0?1:(z<2?ct[r-1][z+1]:0)+(r>=2?ct[r-2][0]:0); long K=R?R:ct[n][0],al=0,left=0;
      #pragma omp parallel for schedule(dynamic,256) reduction(+:al,left)
      for(long k=0;k<K;k++){ mt19937_64 g(k*1000+n); u64 x=R?g()%ct[n][0]:k; W w; int z=0,r=n; while(r){ u64 a=z<2?ct[r-1][z+1]:0; if(x<a){ w.push_back(0); r--; z++; } else { x-=a; w.push_back(1); r-=2; z=0; } }
        Sz s=sizes(w); int G=(s.L&1)?s.A:s.B; for(int p=0;p<2;p++){ Rm live=0; for(int q=nu(n);q<G;q++) if(allowed(w,p,q)) live|=ONE<<q; al+=pop(live); Rm l=test(w,p,live); left+=pop(l); if(l){
          #pragma omp critical
          for(;l;l&=l-1) fprintf(o,"%s %d %d\n",str(w).c_str(),p,low(l)); } } }
      printf("n %d enumerated words %ld allowed %ld left %ld | %.1fs\n",n,K,al,left,omp_get_wtime()-t0); fflush(stdout); } fclose(o); return 0; }
  for(int n=n1;n<=n2;n++){ t0=omp_get_wtime(); vector<Job> J; for(int A=(n-1)/3;A<=(2*n+1)/3;A++) for(int par=0;par<2;par++) for(int a=0;a<2;a++) for(int e=0;e<2;e++) for(int p=0;p<2;p++) J.push_back({n,A,par,a,e,p});
    long cand=0,nodes=0,left=0,sv=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:cand,nodes,left,sv)
    for(size_t k=0;k<J.size();k++){ Run R; R.j=J[k]; R.go(); cand+=R.cand; nodes+=R.nodes; left+=R.left.size(); sv+=R.F.size();
      #pragma omp critical
      for(auto&[s,p,q]:R.left) fprintf(o,"%s %d %d\n",s.c_str(),p,q); }
    printf("n %d from q=%d | nodes %ld half-words open %ld | words tested one by one %ld | demands left %ld | %.1fs\n",n,nu(n),nodes,sv,cand,left,omp_get_wtime()-t0); fflush(stdout); fflush(o); } }
