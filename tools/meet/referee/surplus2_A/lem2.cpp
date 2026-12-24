// The named cuts of SURPLUS2.md §2 (with wide_24dec.md §4 where it says "as in [B]"), transcribed from the text by referee A, one
// function per subsection. Every miss the text states is compared with the true miss, every cut named as usable is tested with U1-U5
// literally (lem1.h), and the bound on |R_x-R_y| is tested. Steps are 1-indexed here as in the text. lemma2s2.cpp was not opened.
// usage: lem2 L0 L1 [count seed]   all words of L letters, or count random words per length
#include "lem1.h"
#include <map>
#include <string>
struct Ctx{ Vec w,rw; int L,v,s,V; bool leaf; int Os; // Os: parity (1-indexed step &1) of O-steps
  bool onE; std::string path; 
  int br(int i)const{ return i>=1&&i<=L&&!w[i-1]; }
  int sur(int i,int j)const{ int r=0; for(int k=std::max(i,1);k<=std::min(j,L);k++) if(!w[k-1]) r+=((k&1)==Os)?1:-1; return r; }
  int Rn(int k)const{ bool O=(k&1)==Os; return (O!=onE)?1:(w[k-1]?1:0); } // nodes of step k on v's side
  int g(int c)const{ int r=0; for(int k=1;k<=L;k++) r+=(k<=c?1:-1)*Rn(k); return r; }
  int miss(int c,bool left)const{ int us=c&1; Word x(Vec(w.begin(),w.begin()+c)),y(Vec(w.begin()+c,w.end())); int X[2]={x.m[0],x.m[1]},Y[2]={y.m[c&1],y.m[1-(c&1)]}; return left?Y[us]-X[1-us]:X[1-us]-Y[us]; }
  int fail(int c)const{ if(c<1||c>=L) return 9; int s0=s-1,v0=2*s0+(leaf?1:0); if(s0>=c+1) return cutFail(w,v0,c); if(s0<=c-2) return cutFail(rw,2*(L-1-s0)+(leaf?1:0),L-c); return 9; } };
static std::string err;
// result: the cut the text ends with; 0 = the text claims this cannot happen / no branch
struct Out{ int c; std::string p; };
#define SAY(x) do{ if(!(x)){ err=std::string("claim fails: ")+#x; return {0,p}; } }while(0)
static bool ok(const Ctx&C,int c){ return C.fail(c)==0; }
static bool K1(const Ctx&C,int c){ if(C.br(1)||!C.br(c)) return false; int z=0; for(int i=2;i<c;i++) z+=C.br(i); return z==0||(z==1&&C.br(c-1)); }
static bool K1m(const Ctx&C,int c){ if(C.br(C.L)||!C.br(c+1)) return false; int z=0; for(int i=c+2;i<C.L;i++) z+=C.br(i); return z==0||(z==1&&C.br(c+2)); }
static int V0(const Ctx&C){ return (!C.leaf&&C.br(C.s)&&C.s>1&&C.s<C.L)?1:0; }
static bool K2(const Ctx&C,int c){ if(!C.br(c+1)) return false; for(int i=c+2;i<C.L;i++) if(C.br(i)&&!(i==C.s&&!C.leaf)) return false; return !C.br(C.L)||V0(C); }
static bool K2m(const Ctx&C,int c){ if(!C.br(c)) return false; for(int i=2;i<c;i++) if(C.br(i)&&!(i==C.s&&!C.leaf)) return false; return !C.br(1)||V0(C); }
static int only(const Ctx&C,int i,int j,int a,int b){ // bare steps among i..j are exactly a, or exactly a and b
  bool A=false,B=false; for(int k=i;k<=j;k++) if(C.br(k)){ if(k==a)A=true; else if(k==b)B=true; else return 0; } return A?(B?2:1):0; }
static bool K3(const Ctx&C,int c){ int s=C.s,L=C.L; if(s!=c+2) return false; bool t; if(C.leaf) t=only(C,c+2,L-1,s+1,s+2)>0; else t=C.br(s)&&only(C,c+2,L-1,s+1,s)==2; if(!t) return false;
  if(C.br(c+1)) return true; for(int i=2;i<c;i++) if(C.br(i)) return false; return true; }
static bool K3m(const Ctx&C,int c){ int s=C.s,L=C.L; if(s!=c-1) return false; bool t; if(C.leaf) t=only(C,2,c-1,s-1,s-2)>0; else t=C.br(s)&&only(C,2,c-1,s-1,s)==2; if(!t) return false;
  if(C.br(c)) return true; for(int i=c+2;i<L;i++) if(C.br(i)) return false; return true; }
static bool tightR(const Ctx&C,int c){ Vec r(C.rw.begin(),C.rw.begin()+(C.L-c)); return tightLeft(r,2*(C.L-C.s)+(C.leaf?1:0)); }
static bool K4(const Ctx&C,int c){ if(!tightR(C,c)) return false; if(C.br(c+1)) return true; for(int i=2;i<c;i++) if(C.br(i)) return false; return C.g(c)>=-1; }
static Out s41(const Ctx&C,int c0){ std::string p="2.1"; int L=C.L,s=C.s; int e=((c0&1)!=C.Os)?c0:c0-1; int S=-C.g(e),S0=-C.g(c0),Ye=C.sur(e+1,L); SAY(Ye<=3&&S<=3); SAY(C.miss(e,true)==S+Ye); SAY(s>=e+2);
  bool xfree=false; for(int i=2;i<e;i++) xfree|=C.br(i);
  if(K1(C,e)){ p+=" K1"; if(!C.br(e-1)){ if(S<=1){ SAY(C.miss(e-1,true)==S+2); if(ok(C,e-1)) return {e-1,p+" a"}; SAY(Ye<=0); return {e-2,p+" b"}; }
      if(s>=e+3){ SAY(C.miss(e+1,true)==S0+1); if(ok(C,e+1)) return {e+1,p+" c"}; SAY(C.br(e+2)); return {e-1,p+" d"}; }
      SAY(C.miss(s+1,false)<=3); if(ok(C,s+1)) return {s+1,p+" e"}; SAY(K1m(C,s+1)); return {e-1,p+" f"}; }
    if(S<=1) return {e-3,p+" g"}; if(s>=e+3){ SAY(C.miss(e+1,true)==S0); if(ok(C,e+1)) return {e+1,p+" h"}; SAY(C.br(e+2)&&Ye<=0); return {e-2,p+" i"}; }
    SAY(C.miss(s+1,false)<=4); if(ok(C,s+1)) return {s+1,p+" j"}; SAY(K1m(C,s+1)&&Ye<=0); return {e-2,p+" k"}; }
  if(C.miss(e,true)==6){ p+=" miss6"; SAY(S==3&&Ye==3&&e==c0-1&&S0==1&&!C.br(e+1)&&C.br(L)); if(xfree) return {e,p+" xfree"}; SAY(!K2(C,e)&&!K3(C,e)&&!K4(C,e));
    if(s>=e+3){ SAY(C.g(e+1)==-1&&C.miss(e+1,true)<=3); return {e+1,p+" far"}; } SAY(C.g(s+1)==3-2*C.br(s+1)&&C.miss(s+1,false)<=4); if(!K2m(C,s+1)) return {s+1,p+" near"}; SAY(C.br(s+1)); SAY(C.g(s+2)==3&&C.miss(s+2,false)<=1); return {s+2,p+" near2"}; }
  bool k2=K2(C,e),k3=K3(C,e),k4=K4(C,e); if(!k2&&!k3&&!k4) return {e,p+" e"};
  if(k2||(k4&&C.br(e+1))){ p+=" K2/4"; SAY(c0==e+1&&S==S0&&Ye<=1); if(ok(C,e-2)) return {e-2,p+" a"}; if(ok(C,e-1)) return {e-1,p+" b"}; SAY(K1(C,e-1)); return {e-3,p+" c"}; }
  if(k3){ p+=" K3"; SAY(s==e+2&&!C.leaf&&C.br(s+1)&&!C.br(e+1)); if(s>=c0+2){ SAY(C.miss(e-1,true)<=4); return {e-1,p+" a"}; } SAY(C.g(s+2)==4-S0&&C.miss(s+2,false)<=5-S0); return {s+2,p+" b"}; }
  SAY(S<=1&&Ye<=0); return {e-2,p+" K4"}; }
static Out s42(const Ctx&C,int c0){ std::string p="2.2"; int L=C.L,s=C.s; int S0=-C.g(c0),X=C.sur(1,s-1),Y=C.sur(s+1,L); auto b=[&](int i){return C.br(i);};
  int A=S0+4-b(s-2)-b(s-1)+Y,B=S0+2-b(s-1)-X,Bm=4-S0-b(s+1)-Y,Am=6-S0-b(s+1)-b(s+2)+X; SAY(C.miss(s-3,true)==A&&C.miss(s-2,true)==B&&C.miss(s+1,false)==Bm&&C.miss(s+2,false)==Am);
  if(B<=5&&Bm<=5){ bool k1=K1(C,s-2),k2=K2(C,s-2),k3=K3(C,s-2),m1=K1m(C,s+1),m2=K2m(C,s+1),m3=K3m(C,s+1); if(!k1&&!k2&&!k3) return {s-2,p+" B"}; if(!m1&&!m2&&!m3) return {s+1,p+" B'"};
    if(m3){ SAY(A<=5); return {s-3,p+" K3'"}; }
    if(k3){ if(m2){ SAY(X==0); return {s+2,p+" K3K2'"}; } SAY(m1&&b(s+2)&&Y==0&&Am==4-S0+X); if(Am<=5) return {s+2,p+" K3K1'"}; SAY(X>=2&&A<=5); return {s-3,p+" K3K1' X>=2"}; }
    SAY(k1&&m1); if(!b(s-3)) return {s-3,p+" K1K1' a"}; if(!b(s+3)) return {s+2,p+" K1K1' b"}; return {s-4,p+" K1K1' c"}; }
  if(B>=6){ SAY(Am<=2); if(!K1m(C,s+2)) return {s+2,p+" ii A'"}; SAY(Bm<=5); if(!K1m(C,s+1)) return {s+1,p+" ii B'"}; SAY(C.miss(s+4,false)<=4); return {s+4,p+" ii s+4"}; }
  SAY(A<=2); if(!K1(C,s-3)) return {s-3,p+" iii A"}; SAY(B<=4); if(!K1(C,s-2)) return {s-2,p+" iii B"}; SAY(C.miss(s-5,true)<=4); return {s-5,p+" iii s-5"}; }
static Out s43(const Ctx&C,int c0){ std::string p="2.3"; int L=C.L,s=C.s; int e=((c0&1)!=C.Os)?c0:c0-1; int S=-C.g(e),S0=-C.g(c0),Ye=C.sur(e+1,L); int m=C.miss(e,true); SAY(m==S+C.sur(1,e)&&m<=6);
  bool yfree=false; for(int i=e+2;i<L;i++) if(C.br(i)&&!(i==s&&!C.leaf)) yfree=true; bool k1=K1(C,e),k2=K2(C,e),k3=K3(C,e),k4=K4(C,e);
  if(m==6){ p+=" miss6"; SAY(S==3&&e==c0-1&&S0==1&&s>=e+3&&C.br(1)&&!k1); if(yfree&&!tightR(C,e)&&!k3) return {e,p+" e"}; SAY(C.g(e+1)==-1&&C.miss(e+1,true)<=2); return {e+1,p+" e+1"}; }
  if(!k1&&!k2&&!k3&&!k4) return {e,p+" e"}; if(k1){ SAY(C.g(e-2)==-S-2); return {e-2,p+" K1"}; }
  if(k2||(k4&&C.br(e+1))){ p+=" K2/4"; SAY(Ye>=1&&C.miss(e-1,true)==S+2-C.br(e)-Ye); if(!K1(C,e-1)) return {e-1,p+" a"}; SAY(!C.br(e)); if(S>=2){ SAY(c0==e+1&&C.miss(e+1,true)<=1); return {e+1,p+" b"}; }
    if(!C.br(e-2)){ SAY(C.g(e-2)==-S-4&&C.miss(e-2,true)==S+4); return {e-2,p+" c"}; } SAY(C.g(e-3)==-S-4&&C.miss(e-3,true)<=4); return {e-3,p+" d"}; }
  if(k3){ SAY(s==e+2&&C.leaf&&e==c0&&S<=1&&Ye>=-1&&C.miss(e-1,true)<=4); return {e-1,p+(C.br(e+1)?" K3 bare":" K3")}; }
  SAY(S<=1&&Ye>=0); if(!C.br(e)) return {e-1,p+" K4 a"}; return {e-2,p+" K4 b"}; }
static Out s44(const Ctx&C,int c0){ std::string p="2.4"; int L=C.L,s=C.s; int S0=-C.g(c0),X=C.sur(1,s-1),Y=C.sur(s+1,L); auto b=[&](int i){return C.br(i);}; int B=S0+2+C.sur(1,s-2),A=S0+4-b(s-2)-b(s-1)-Y,Bm=4-S0-b(s+1)+Y,Am=6-S0-b(s+1)-b(s+2)-X;
  SAY(C.miss(s-2,true)==B&&C.miss(s-3,true)==A&&C.miss(s+1,false)==Bm&&C.miss(s+2,false)==Am&&B<=6&&C.miss(s-4,true)==S0+6-b(s-2)-b(s-3)+C.sur(1,s-2));
  if(B==6){ SAY(S0==1&&b(1)); bool yf=false; for(int i=s;i<L;i++) yf|=b(i); SAY(!K3(C,s-2)); if(yf) return {s-2,p+" miss6 B"}; SAY(Bm<=4); return {s+1,p+" miss6 B'"}; }
  bool k1=K1(C,s-2),k2=K2(C,s-2),k3=K3(C,s-2); if(!k1&&!k2&&!k3) return {s-2,p+" B"}; if(k1) return {s-4,p+" K1"};
  if(k2){ SAY(Y==0); if(!K3m(C,s+1)) return {s+1,p+" K2 B'"}; return {s-3,p+" K2 A"}; }
  if(b(s-1)){ SAY(Y>=-1&&A<=5); return {s-3,p+" K3 bare"}; } if(A<=5) return {s-3,p+" K3 A"}; SAY(S0==1&&Y==-1&&!b(s-2)&&b(s+2)&&Am<=4); return {s+2,p+" K3 A'"}; }
static Out s45(const Ctx&C,int c0){ std::string p="2.5"; int L=C.L,s=C.s; int S0=-C.g(c0),X=C.sur(1,s-1),Y=C.sur(s+1,L); auto b=[&](int i){return C.br(i);}; int V=b(s); int A=S0+4-b(s-1)-b(s-2)+X,B=S0+2-b(s-1)-V-Y,Bm=4-S0-b(s+1)-V-X,Am=6-S0-b(s+1)-b(s+2)+Y;
  SAY(C.miss(s-2,true)==B&&C.miss(s-3,true)==A&&C.miss(s+1,false)==Bm&&C.miss(s+2,false)==Am);
  if(B<=5&&Bm<=5){ bool k1=K1(C,s-2),k2=K2(C,s-2),k3=K3(C,s-2),m1=K1m(C,s+1),m2=K2m(C,s+1),m3=K3m(C,s+1); if(!k1&&!k2&&!k3) return {s-2,p+" B"}; if(!m1&&!m2&&!m3) return {s+1,p+" B'"};
    if(k3){ SAY(Am<=5); return {s+2,p+" K3"}; } if(m3){ SAY(A<=4); return {s-3,p+" K3'"}; } SAY(k1&&m1); if(!b(s-3)) return {s-3,p+" K1K1' a"}; SAY(!b(s-1)); if(b(s+1)){ SAY(!b(s+3)&&Am==4-S0); return {s+2,p+" K1K1' b"}; } SAY(Y>=0&&C.miss(s-4,true)<=5&&C.g(s-4)==-S0-4); return {s-4,p+" K1K1' c"}; }
  if(B>=6){ SAY(Am<=2&&!K1m(C,s+2)); if(!K2m(C,s+2)) return {s+2,p+" ii A'"}; SAY(X>=-1&&Bm<=4); return {s+1,p+(V?" ii B' V":" ii B'")}; }
  SAY(A<=2); if(K1(C,s-3)){ SAY(b(s-1)&&!b(s-4)&&!b(s-2)&&S0==0); return {s-5,p+" iii s-5"}; } if(K2(C,s-3)){ SAY(B<=3); return {s-2,p+(V?" iii B V":" iii B")}; } return {s-3,p+" iii A"}; }
int main(int argc,char**arg){ int L0=atoi(arg[1]),L1=atoi(arg[2]); long cnt=argc>3?atol(arg[3]):0; u64 seed=argc>4?atoll(arg[4]):1; std::map<std::string,long> hist; long pairs=0,bad=0,skip=0; int gm[2]={0,0};
  auto cls=[&](const Vec&a,int o){ int L=a.size(),cur=0; for(int i=2;i<L;i++){ if(!a[i-1]) cur+=((i&1)==o)?1:-1; if(cur<0)cur=0; if(cur>2) return false; } return true; };
  auto doWord=[&](const Vec&a,std::map<std::string,long>&H,long&P,long&Bd,long&Sk,int*G){ int L=a.size(); Vec ra(a.rbegin(),a.rend()); Word w(a);
    for(int o=0;o<2;o++) if(cls(a,o)) for(int v=0;v<2*L;v++) if(isNode(w,v)) { 
      Ctx C; C.L=L; int s=(v>>1)+1; C.leaf=v&1; C.Os=o; C.onE=(((s&1)==o)==C.leaf); C.s=s; C.w=a; C.rw=ra;
      auto bal=[&]{ int c=0,g=0; for(int k=1;k<=L;k++) g-=C.Rn(k); while(c<L){ int q=g+2*C.Rn(c+1); if(q>0) break; g=q; c++; } return c; };
      int c0=bal(); if(C.s<=c0){ C.w=ra; C.rw=a; C.s=L+1-s; C.Os=(L&1)?o:1-o; if(!(L&1)) C.Os=1-o; else C.Os=o; c0=bal(); if(C.s<=c0){ Bd++;
        #pragma omp critical
        if(bad+Bd<5) printf("MIRROR %s v=%d O=%d\n",w.str().c_str(),v,o); continue; } }
      if(c0<11||L-c0<11){ Sk++; continue; } P++; err=""; Out r; if(C.onE){ if(C.leaf&&C.s==c0+1) r=s42(C,c0); else r=s41(C,c0); } else if(C.s>=c0+2) r=s43(C,c0); else if(C.leaf) r=s44(C,c0); else r=s45(C,c0);
      int f=r.c?C.fail(r.c):-1; int g=r.c?abs(C.g(r.c)):0; int lim=C.onE?8:6; if(f!=0||g>lim||err!=""){ Bd++;
        #pragma omp critical
        printf("FAIL %s v=%d O=%d %s cut %d why U%d |g| %d %s\n",Word(C.w).str().c_str(),2*(C.s-1)+C.leaf,C.Os,r.p.c_str(),r.c,f,g,err.c_str()); } H[r.p]++; G[C.onE]=std::max(G[C.onE],g); } };
  for(int L=L0;L<=L1;L++){ std::vector<Vec> W; if(!cnt){ Vec c; auto rec=[&](auto&&self)->void{ int l=c.size(); if(l==L){ if(inClass(c)) W.push_back(c); return; } for(int b=0;b<2;b++){ if(!b&&l>=2&&!c[l-1]&&!c[l-2]) continue; c.push_back(b); if(l%4||inClass(c)) self(self); c.pop_back(); } }; rec(rec); }
    long N=cnt?cnt:W.size();
    #pragma omp parallel
    { std::map<std::string,long> H; long P=0,B=0,K=0; int G[2]={0,0}; 
      #pragma omp for schedule(dynamic,16)
      for(long i=0;i<N;i++){ if(!cnt){ doWord(W[i],H,P,B,K,G); continue; } std::mt19937_64 r(seed*1000003+L*7919+i); int o=r()&1,q=1+r()%9,q2=1+r()%9; bool mid=r()&1; int far=(int)(r()%3); Vec a; int cur=0; // half of the words: bare steps only near the middle and the ends. random word: surplus walk kept <=2 for name o; rates differ by side
          for(int l=0;l<L;l++){ bool O=((l+1)&1)==o; int b=(int)(r()%10)<(O?q:q2)?0:1; if(mid&&abs(2*l-L)>14&&l>far&&l<L-1-far) b=1; if(!b&&l>=2&&!a[l-1]&&!a[l-2]) b=1; if(!b&&l>0&&l<L-1){ int nx=std::max(0,cur+(O?1:-1)); if(nx>2) b=1; else cur=nx; } a.push_back(b); } doWord(a,H,P,B,K,G); }
      #pragma omp critical
      { for(auto&h:H) hist[h.first]+=h.second; pairs+=P; bad+=B; skip+=K; gm[0]=std::max(gm[0],G[0]); gm[1]=std::max(gm[1],G[1]); } } }
  for(auto&h:hist) printf("  %-24s %ld\n",h.first.c_str(),h.second); printf("L %d..%d %s: pairs %ld (too close to an end, not counted: %ld) FAIL %ld | largest |g|: v on O %d, v on E %d | branches %zu\n",L0,L1,cnt?"random":"all",pairs,skip,bad,gm[0],gm[1],hist.size()); }
