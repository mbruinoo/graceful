// Reader B, surplus 2. Follows notes/proofs/surplus2_25dec.md literally.
//   follow cuts  N seed lo hi : section 4. N random words of lo..hi nodes; for every node the cut the text names; every statement of the
//                               text on the way is tested (A), then U1 to U5 are tested from the wording of Lemma 1 by separate code.
//   follow one WORD step leaf place fw lw : complete search for one demand; wish = 2*(not on last 5)+parity, 4 = none (own lead, section 9)
//   follow build N seed lo hi : sections 3 to 5. N random demands; the labelling is built as in the proof of Lemma 1 (from 98 nodes on
//                               with the cut of section 4, below with any cut that meets U1 to U5, small pieces by search) and tested from the definition.
// No code from the writer, from referee A or from check_wide. Words are strings, sums and places are kept in vectors: no masks at all.
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <map>
#include <array>
#include <algorithm>
#include <random>
#include <omp.h>
using std::string; using std::vector;
static const char*BR="";
#define A(c) do{ if(!(c)){ fprintf(stderr,"STATEMENT FAILS line %d: %s   [%s]\n",__LINE__,#c,BR); throw 1; } }while(0)

// steps 1..L; side of a node = parity of its step (spine) or the other parity (leaf)
struct W{ string a; int L; vector<std::array<int,2>> k; // k[c][p] = nodes on side p in steps 1..c
  vector<int> z;                                          // z[c] = bare steps among 1..c
  explicit W(const string&s):a(s),L(s.size()),k(s.size()+1),z(s.size()+1){ k[0]={0,0}; z[0]=0; for(int i=1;i<=L;i++){ k[i]=k[i-1]; k[i][i&1]++; if(!bare(i))k[i][!(i&1)]++; z[i]=z[i-1]+bare(i); } }
  bool bare(int i)const{ return a[i-1]=='0'; }
  int m(int p)const{ return k[L][p]; } int n()const{ return m(0)+m(1); }
  int nb(int i,int j)const{ return j<i?0:z[j]-z[i-1]; }   // bare steps among i..j
  W rev()const{ return W(string(a.rbegin(),a.rend())); } W sub(int i,int j)const{ return W(a.substr(i-1,j-i+1)); } };
struct V{ int s; bool leaf; int side()const{ return (s+leaf)&1; } };
static int SURP=2; // SUR=3: control, must fail
static bool inclass(const string&a,int o){ int L=a.size(),cur=0; for(int i=1;i+1<L;i++) if(a[i-1]=='0'&&a[i]=='0'&&a[i+1]=='0') return false;
  for(int i=2;i<L;i++){ if(a[i-1]=='0') cur+=(i&1)==o?1:-1; if(cur<0)cur=0; if(cur>SURP) return false; } return true; }

// ---- section 2: tight shapes at the left end. 0 none, else 1..4 and the run [q,q+r-1]
static int tight(const W&w,V v,int&q,int&r){ int L=w.L; auto run=[&](int i){ int j=i; while(j<L&&w.bare(j)) j++; return j-i; }; auto clean=[&](int i){ return w.nb(i,L-1)==0; };
  if(v.s==1&&v.leaf){ q=2; r=run(2); if(r<=2&&clean(2+r)) return 1; }
  if(v.s==1&&!v.leaf&&w.bare(1)){ q=2; r=run(2); if(r>=1&&r<=2&&clean(2+r)) return 2; }
  if(v.s==2&&v.leaf&&L>2){ q=3; r=run(3); if(r>=1&&r<=2&&clean(3+r)) return 3; }
  if(v.s==2&&!v.leaf&&L>3&&w.bare(2)&&w.bare(3)&&clean(4)){ q=3; r=1; return 4; }
  return 0; }
struct Wish{ bool on=false; int par=0; bool notlast=false; };
static Wish turn(Wish x,int size){ if(x.on){ x.par=(size-1-x.par)&1; x.notlast=!x.notlast; } return x; }
static bool meets(const Wish&x,int p,int size){ return !x.on||((p&1)==x.par&&(x.notlast?p<=size-6:p>=5)); }
static bool allowed(const W&w,V v,int t,Wish f,Wish l,bool*anyforced=nullptr){ int L=w.L; vector<int> kn(L+1,-1); if(v.s==1)f.on=false; if(v.s==L)l.on=false; if(anyforced)*anyforced=false;
  if(!v.leaf) kn[v.s]=t&1; if(f.on) kn[1]=f.par; if(l.on) kn[L]=l.par; W m=w.rev(); int sz=w.m(v.side());
  for(int right=0;right<2;right++) for(int in=0;in<2;in++){ if((in?sz-1-t:t)!=0) continue; const W&u=right?m:w; V x=right?V{L+1-v.s,v.leaf}:v; int q,r,sh=tight(u,x,q,r); if(!sh) continue;
    Wish g=right?l:f; int g1=u.m(1); if(in) g=turn(g,g1); if(sh==3&&g.on&&g.notlast&&(r==2||g.par==1)) continue; if(sh==4&&g.on&&g.notlast&&g.par==0) continue;
    auto put=[&](int st,int p){ if(anyforced)*anyforced=true; if(in) p=(u.m(st&1)-1-p)&1; kn[right?L+1-st:st]=p; };
    if(sh==1){ put(1,0); for(int i=0;i<r;i++) put(q+i,1); } if(sh==2) for(int i=0;i<r;i++) put(q+i,i); if(sh==3) for(int i=0;i<r;i++) put(q+i,1); if(sh==4) put(3,0); }
  int D=((w.m(0)-1)*(w.m(1)-1))&1; for(int i=1;i<=L;i++){ bool two=(i==1||i==L)?!w.bare(i):w.bare(i); if(!two) continue; if(kn[i]<0) return true; D^=kn[i]; } return D==0; }

// ---- Lemma 1, U1 to U5 from the wording. v right of the cut c, s>=c+2. 0 = all hold
static int U(const W&w,V v,int c){ int L=w.L; if(c<1||v.s<c+2) return 9; W x=w.sub(1,c),y=w.sub(c+1,L); V vy{v.s-c,v.leaf}; int R=v.side(),P=c&1,Q=!P; int Rx=w.k[c][R],Ry=w.m(R)-Rx,Px=w.k[c][P],Qy=w.m(Q)-w.k[c][Q];
  auto pfree=[](const W&p,int no){ for(int i=2;i<p.L;i++) if(p.bare(i)&&i!=no) return true; return false; }; bool xf=pfree(x,-1),yf=pfree(y,vy.leaf?-1:vy.s); int q,r; bool tl=tight(y,vy,q,r),tr=tight(y.rev(),V{y.L+1-vy.s,vy.leaf},q,r);
  if(Rx>Ry) return 1; if(!(Qy-Px<=5||(Qy-Px==6&&xf&&yf&&!tl&&!tr))) return 2; if(!(!x.bare(c)||xf||x.bare(1))) return 3;
  bool vint=!vy.leaf&&vy.s<y.L&&y.bare(vy.s); if(!(!y.bare(1)||yf||(y.bare(y.L)&&!vint))) return 4;
  if(c>=3&&x.bare(c)&&x.bare(c-1)&&x.nb(1,c-2)==0) return 5; if((tl||tr)&&!(!y.bare(1)&&(xf||(tr&&Ry>=Rx+2)))) return 5; return 0; }

// ---- section 4
struct Cut{ int c; bool left; }; // left: v right of the cut
struct Ctx{ const W&w; W m; V v; int o,L,s,R; bool onE;
  Ctx(const W&w_,V v_,int o_):w(w_),m(w_.rev()),v(v_),o(o_),L(w_.L),s(v_.s),R(v_.side()),onE(v_.side()!=o_){}
  int b(int i)const{ return w.bare(i); } int sur(int i,int j)const{ int r=0; for(;i<=j;i++) if(b(i)) r+=(i&1)==o?1:-1; return r; }
  int g(int c)const{ return 2*w.k[c][R]-w.m(R); }
  int miss(int c,bool left)const{ int P=c&1,Q=!P; int d=(w.m(Q)-w.k[c][Q])-w.k[c][P]; if(!left) d=-d;
    bool cO=(c&1)==o; int t; if(left) t=-g(c)+(onE?(cO?-sur(1,c):sur(c+1,L)):(cO?-sur(c+1,L):sur(1,c))); else t=g(c)+(onE?(cO?sur(1,c):-sur(c+1,L)):(cO?sur(c+1,L):-sur(1,c))); A(t==d); return d; }
  static int kill(const W&w,V v,int c,int g){ int L=w.L,s=v.s,k=0; bool vint=!v.leaf&&s<L&&w.bare(s); auto nb=[&](int i,int j){ return w.nb(i,j); }; bool u=w.bare(c+1), xn=nb(2,c-1)==0;
    if(!w.bare(1)&&w.bare(c)&&nb(2,c-2)==0) k|=1; if(u&&nb(c+2,L-1)-(vint?1:0)==0&&(!w.bare(L)||vint)) k|=2;
    if(s==c+2){ bool near=v.leaf?(w.bare(s+1)&&nb(s+3,L-1)==0&&!w.bare(s)):(w.bare(s)&&w.bare(s+1)&&nb(s+2,L-1)==0); if(near&&(u||xn)) k|=4; }
    { bool t=false; if(v.leaf&&s==L) t=nb(c+2,L-1)==0||(w.bare(L-1)&&nb(c+2,L-3)==0); // shape I, runs 0, 1, 2 (three in a row do not occur)
      if(!v.leaf&&s==L&&w.bare(L)) t=w.bare(L-1)&&nb(c+2,L-3)==0; if(v.leaf&&s==L-1) t=w.bare(L-2)&&nb(c+2,L-4)==0; if(!v.leaf&&s==L-1&&w.bare(s)) t=w.bare(L-2)&&nb(c+2,L-3)==0;
      if(v.leaf&&s==L&&!w.bare(L-1)&&nb(c+2,L-1)>0) t=false; if(t&&(u||(xn&&g>=-1))) k|=8; } return k; }
  int kl(int c)const{ return kill(w,v,c,g(c)); } int kr(int c)const{ return kill(m,V{L+1-s,v.leaf},L-c,-g(c)); }
  bool yfree(int c)const{ return w.nb(c+2,L-1)-((!v.leaf&&s<L&&s>=c+2)?b(s):0)>0; } bool xfree(int c)const{ return w.nb(2,c-1)>0; } bool Lfree(int c)const{ return w.nb(2,c-1)-((!v.leaf&&s>1&&s<=c-1)?b(s):0)>0; }
  bool ytight(int c)const{ W y=w.sub(c+1,L); V vy{s-c,v.leaf}; int q,r; return tight(y,vy,q,r)||tight(y.rev(),V{y.L+1-vy.s,vy.leaf},q,r); }
};
static std::map<string,long> cnt; static int maxg[2];
#define USE(name,cc,lft,mx) do{ BR=name; int c_=cc; bool l_=lft; A(C.miss(c_,l_)<=(mx)); A(abs(C.g(c_))<=(C.onE?8:6)); A(l_?C.g(c_)<=0:C.g(c_)>=0); if(tag)*tag=name; return Cut{c_,l_}; }while(0)
// v on step s>=c0+1 (after mirroring). Returns the cut named by the text
static Cut name(const Ctx&C,string*tag){ BR="start"; auto g=[&](int c){return C.g(c);}; auto b=[&](int i){return C.b(i);}; auto sur=[&](int i,int j){return C.sur(i,j);}; auto ml=[&](int c){return C.miss(c,true);}; auto mr=[&](int c){return C.miss(c,false);};
  int L=C.L,s=C.s; const W&w=C.w; int c0=0; while(c0+1<=L&&g(c0+1)<=0) c0++; int s0=-g(c0); A(s0==0||s0==1); A(c0>=11&&L-c0>=11); A(s>=c0+1); int e=(c0&1)==C.o?c0-1:c0, sg=-g(e); int bb=b(L);
  if(C.onE&&(!C.v.leaf||s>=c0+2)){ // 4.1
    A(s>=e+2); A(sg<=3); if(sg>=2) A(e==c0-1&&!b(e+1)); int Ye=sur(e+1,L); A(Ye<=3); A(ml(e)==sg+Ye); int k=C.kl(e);
    if(k&1){ if(!b(e-1)){ BR="4.1 K1 10";
        if(sg<=1){ A(ml(e-1)==sg+2); if(!C.kl(e-1)) USE("4.1 K1a",e-1,true,3); A(Ye<=0); USE("4.1 K1b",e-2,true,4); }
        if(s>=e+3){ A(ml(e+1)==s0+1); if(!C.kl(e+1)) USE("4.1 K1c",e+1,true,2); A(b(e+2)); USE("4.1 K1d",e-1,true,5); }
        A(g(s+1)==4-s0-2*b(s+1)); if(!C.kr(s+1)) USE("4.1 K1e",s+1,false,3); A(C.kr(s+1)==1); A(b(s+2)); USE("4.1 K1f",e-1,true,5); }
      BR="4.1 K1 100"; A(!b(e+1)&&!b(e-2)); if(sg<=1) USE("4.1 K1g",e-3,true,5);
      if(s>=e+3){ A(ml(e+1)==s0); if(!C.kl(e+1)) USE("4.1 K1h",e+1,true,1); A(b(e+2)&&Ye<=0); USE("4.1 K1i",e-2,true,5); }
      if(!C.kr(s+1)) USE("4.1 K1j",s+1,false,4); A(C.kr(s+1)==1); A(Ye<=0); USE("4.1 K1k",e-2,true,5); }
    if(ml(e)==6){ BR="4.1 miss6"; A(sg==3&&Ye==3&&e==c0-1&&s0==1&&!b(e+1)&&bb&&(L&1)==C.o); { int q=0; for(int i=e+3;i<L;i+=2) q+=b(i); A(q>=2); } A(C.yfree(e)&&!C.ytight(e)&&!k); if(C.xfree(e)) USE("4.1 m6 free",e,true,6);
      A(w.nb(2,e-1)==0); if(s>=e+3) USE("4.1 m6a",e+1,true,3); A(s==c0+1); A(g(s+1)==3-2*b(s+1)); if(!C.kr(s+1)) USE("4.1 m6b",s+1,false,4); A(C.kr(s+1)==2); A(b(s+1)&&g(s+2)==3); USE("4.1 m6c",s+2,false,1); }
    if(!k) USE("4.1 e",e,true,5);
    if((k&2)||((k&8)&&b(e+1))){ BR="4.1 K2"; A(c0==e+1&&sg<=1&&Ye<=1); int m2=ml(e-2),k2=C.kl(e-2); A(m2<=6-b(e-1)-b(e)); A((k2&~1)==0); if(!k2&&(m2<=5||C.xfree(e-2))) USE("4.1 K2a",e-2,true,6);
      A(ml(e-1)<=5); int k1=C.kl(e-1); A((k1&~1)==0); if(!k1) USE("4.1 K2b",e-1,true,5); A((k2&1)&&b(e-1)&&b(e-2)&&!b(e)); USE("4.1 K2c",e-3,true,5); }
    if(k&4){ BR="4.1 K3"; A(!C.v.leaf&&b(s)&&b(s+1)&&s==e+2&&!b(e+1)&&w.nb(2,e-1)==0); if(s>=c0+2){ A(e==c0&&sg<=1); USE("4.1 K3a",e-1,true,4);} A(g(s+2)==4-s0); USE("4.1 K3b",s+2,false,5); }
    BR="4.1 K4"; A(k==8&&!b(e+1)&&w.nb(2,e-1)==0&&sg<=1&&Ye<=0); USE("4.1 K4",e-2,true,5); }
  if(C.onE){ // 4.2
    BR="4.2"; A(s==c0+1&&C.v.leaf); int X=sur(1,s-1),Y=sur(s+1,L); int mB=ml(s-2),mB1=mr(s+1); A(ml(s-3)==s0+4-b(s-2)-b(s-1)+Y); A(mB==s0+2-b(s-1)-X); A(mB1==4-s0-b(s+1)-Y); A(mr(s+2)==6-s0-b(s+1)-b(s+2)+X); int k=C.kl(s-2),h=C.kr(s+1);
    if(mB<=5&&mB1<=5){ if(!k) USE("4.2i B",s-2,true,5); if(!h) USE("4.2i B'",s+1,false,5);
      if(h&4) USE("4.2i K3'",s-3,true,5);
      if(k&4){ A(!b(s+3)); if(h&2) A(X==0); if(mr(s+2)<=5) USE("4.2i K3 A'",s+2,false,5); A((h&1)&&X>=2&&Y==0); USE("4.2i K3 A",s-3,true,5); }
      A((k&1)&&(h&1)); if(!b(s-3)) USE("4.2i K1K1 a",s-3,true,5); A(!b(s-1)&&X==0); if(!b(s+3)) USE("4.2i K1K1 b",s+2,false,5); A(!b(s+1)&&g(s-4)==-s0-4); USE("4.2i K1K1 c",s-4,true,5); }
    if(mB>=6){ BR="4.2ii"; A(X+b(s-1)<=s0-4); int q=C.kr(s+2); if(!q) USE("4.2ii A'",s+2,false,2); A(q==1); A(mB1==5-s0-b(s+2)-b(s+4)); if(!h) USE("4.2ii B'",s+1,false,5); A(h==1&&b(s+2)&&b(s+3)&&!b(s+1)&&!b(s+4)); A(g(s+4)==8-s0); USE("4.2ii s+4",s+4,false,4); }
    BR="4.2iii"; A(Y+b(s+1)<=-2-s0); int q=C.kl(s-3); if(!q) USE("4.2iii A",s-3,true,2); A(q==1); A(X==-1+b(s-4)+b(s-2)-b(s-1)); A(mB==s0+3-b(s-4)-b(s-2)); if(!k) USE("4.2iii B",s-2,true,4); A(k==1&&b(s-3)&&b(s-2)&&!b(s-4)&&!b(s-1)); A(g(s-5)==-s0-6); USE("4.2iii s-5",s-5,true,4); }
  if(s>=c0+2){ // 4.3
    BR="4.3"; A(e==c0||sg==s0+2); int Ye=sur(e+1,L),k=C.kl(e); A(ml(e)==sg+sur(1,e)&&ml(e)<=6);
    if(ml(e)==6){ BR="4.3 miss6"; A(sg==3&&e==c0-1&&s>=e+3&&b(1)&&w.nb(2,e-1)>=2&&!(k&1)); if(C.yfree(e)&&!C.ytight(e)) USE("4.3 m6 free",e,true,6); A(!b(e+2)); USE("4.3 m6",e+1,true,2); }
    if(!k) USE("4.3 e",e,true,5);
    if(k&1){ A(b(e)); USE("4.3 K1",e-2,true,5); }
    if((k&2)||((k&8)&&b(e+1))){ BR="4.3 K2"; A(b(e+1)&&Ye>=1); A(ml(e-1)==sg+2-b(e)-Ye&&ml(e-1)<=4); int q=C.kl(e-1); if(!q) USE("4.3 K2a",e-1,true,4); A(q==1&&b(e-1)&&!b(e)); if(sg>=2){ A(c0==e+1&&s>=e+3&&!b(e+2)); A(ml(e+1)==s0-Ye+1); USE("4.3 K2b",e+1,true,1); }
      if(!b(e-2)) USE("4.3 K2c",e-2,true,5); USE("4.3 K2d",e-3,true,4); }
    if(k&4){ BR="4.3 K3"; A(s==e+2&&C.v.leaf&&!b(s)&&b(s+1)&&e==c0&&sg<=1&&Ye>=-1); USE("4.3 K3",e-1,true,4); }
    BR="4.3 K4"; A(k==8&&!b(e+1)&&w.nb(2,e-1)==0&&sg<=1&&Ye>=0); if(!b(e)) USE("4.3 K4a",e-1,true,3); A(b(1)); USE("4.3 K4b",e-2,true,4); }
  int X=sur(1,s-1),Y=sur(s+1,L),V=C.v.leaf?0:b(s);
  if(C.v.leaf){ // 4.4
    BR="4.4"; int S=sur(1,s-2),k=C.kl(s-2); A(ml(s-2)==s0+2+S&&S<=3); A(ml(s-4)==s0+6-b(s-2)-b(s-3)+S); A(ml(s-3)==s0+4-b(s-2)-b(s-1)-Y); A(mr(s+1)==4-s0-b(s+1)+Y); A(mr(s+2)==6-s0-b(s+1)-b(s+2)-X);
    if(S+s0+2==6){ BR="4.4 miss6"; A(b(1)&&w.nb(2,s-3)>=2&&!(k&1)); A(!C.ytight(s-2)); if(C.yfree(s-2)) USE("4.4 m6 free",s-2,true,6); A(w.nb(s,L-1)==0); USE("4.4 m6",s+1,false,4); }
    if(!k) USE("4.4 B",s-2,true,5); if(k&1) USE("4.4 K1",s-4,true,5);
    if(k&2){ BR="4.4 K2"; A(b(s-1)&&Y==0); int h=C.kr(s+1); if(!h) USE("4.4 K2 B'",s+1,false,4); A(h==4); USE("4.4 K2 A",s-3,true,4); }
    BR="4.4 K3"; A(k==4&&b(s+1)&&Y>=-1); if(b(s-1)) USE("4.4 K3 bare",s-3,true,5); A(w.nb(2,s-3)==0); if(ml(s-3)<=5) USE("4.4 K3 A",s-3,true,5); A(s0==1&&Y==-1&&!b(s-2)&&b(s+2)&&X>=-1); USE("4.4 K3 A'",s+2,false,4); }
  // 4.5
  BR="4.5"; int mB=ml(s-2),mB1=mr(s+1),k=C.kl(s-2),h=C.kr(s+1); A(ml(s-3)==s0+4-b(s-1)-b(s-2)+X); A(mB==s0+2-b(s-1)-V-Y); A(mB1==4-s0-b(s+1)-V-X); A(mr(s+2)==6-s0-b(s+1)-b(s+2)+Y);
  if(mB<=5&&mB1<=5){ if(!k) USE("4.5i B",s-2,true,5); if(!h) USE("4.5i B'",s+1,false,5); if(k&4) USE("4.5i K3",s+2,false,5); if(h&4) USE("4.5i K3'",s-3,true,4);
    A((k&1)&&(h&1)); if(!b(s-3)) USE("4.5i K1K1 a",s-3,true,5); A(!b(s-1)); if(b(s+1)){ A(!b(s+3)&&Y==0); USE("4.5i K1K1 b",s+2,false,4); } A(Y==1-b(s+3)&&g(s-4)==-s0-4); USE("4.5i K1K1 c",s-4,true,5); }
  if(mB>=6){ BR="4.5ii"; A(Y<=-3); int q=C.kr(s+2); if(!q) USE("4.5ii A'",s+2,false,2); A(q==2&&!b(s+1)&&w.nb(2,s-1)==0&&V+X>=0); USE("4.5ii B'",s+1,false,4); }
  BR="4.5iii"; A(X<=-2-s0-b(s+1)-V); int q=C.kl(s-3); if(!q) USE("4.5iii A",s-3,true,2); if(q&1){ A(b(s-1)&&!b(s-4)&&!b(s-2)&&s0==0&&b(s-3)); USE("4.5iii K1",s-5,true,4); } A(q==2&&V+Y>=0&&!b(s-1)&&!b(s+1)); USE("4.5iii K2",s-2,true,3); }

struct Named{ bool mirrored; Cut q; int o; string tag; };
static Named theCut(const W&w,const W&wr,V v,int o){ int R=v.side(); int c0=0; while(c0+1<=w.L&&2*w.k[c0+1][R]<=w.m(R)) c0++; Named N; N.mirrored=false; N.o=o;
  if(v.s>=c0+1){ Ctx C(w,v,o); N.q=name(C,&N.tag); return N; } N.mirrored=true; N.o=(w.L+1-o)&1; Ctx C(wr,V{w.L+1-v.s,v.leaf},N.o); N.q=name(C,&N.tag); return N; }
// the cut as a left cut of a word: (word, v, c) = the reading in which v is right of the cut
static void asLeft(const W&w,const W&wr,V v,const Named&N,bool&rev,int&c){ rev=N.mirrored; c=N.q.c; if(!N.q.left){ rev=!rev; c=w.L-c; } }

// ---- random words of the class with n nodes: far parts leafed, sparse, dense or alternating, a free window near the middle
typedef std::mt19937_64 G;
static string rword(int n,G&r,int o){ int st[3][2]; for(auto&q:st){ int kind=r()%6; q[0]=q[1]=kind==0?0:kind==1?3:kind==2?20:kind==3?45:0; if(kind==4){q[o]=80;q[!o]=60;} if(kind==5){q[!o]=90;q[o]=10;} } int mid=n/2+(int)(r()%21)-10,wd=8+r()%8; int wp=20+r()%60; if(r()%8==0) for(auto&q:st) q[0]=q[1]=0;
  string a; int m=0,cur=0; bool lo=r()%2,hi=r()%2; int need=-1; (void)need;
  while(m<n){ int i=a.size()+1; bool win=abs(m-mid)<=wd; auto*q=st[win?1:(m<mid?0:2)]; int p=win?wp:q[i&1]; bool z=(int)(r()%100)<p; if(i==1) z=lo; if(n-m==1) z=true; else if(n-m==2&&hi) z=false; int l=a.size(); if(z&&l>=2&&a[l-1]=='0'&&a[l-2]=='0'){ if(n-m==1) return ""; z=false; }
    if(z&&i>1&&n-m>1){ int x=std::max(0,cur+((i&1)==o?1:-1)); if(x>SURP) z=false; else cur=x; } a.push_back(z?'0':'1'); m+=z?1:2; }
  if(!inclass(a,o)) return ""; return a; }

// ---- labellings. place of spine step i: sp[i], of its leaf: lp[i] (-1: none)
struct Lab{ vector<int> sp,lp; };
static bool valid(const W&w,const Lab&f){ int n=w.n(); vector<vector<int>> occ{vector<int>(w.m(0),0),vector<int>(w.m(1),0)}; vector<int> sums(n-1,0); auto pl=[&](int side,int p){ if(p<0||p>=w.m(side)) return false; return occ[side][p]++==0; }; auto ed=[&](int a,int b){ int q=a+b; if(q<0||q>n-2) return false; return sums[q]++==0; };
  for(int i=1;i<=w.L;i++){ if(!pl(i&1,f.sp[i])) return false; if(!w.bare(i)){ if(!pl(!(i&1),f.lp[i])||!ed(f.sp[i],f.lp[i])) return false; } if(i>1&&!ed(f.sp[i-1],f.sp[i])) return false; } return true; }
struct Dem{ V v; int t; Wish f,l; };
static bool good(const W&w,const Lab&F,const Dem&d){ return valid(w,F)&&(d.v.leaf?F.lp[d.v.s]:F.sp[d.v.s])==d.t&&(d.v.s==1||meets(d.f,F.sp[1],w.m(1)))&&(d.v.s==w.L||meets(d.l,F.sp[w.L],w.m(w.L&1))); }
static Lab flipL(const W&w,Lab F){ for(int i=1;i<=w.L;i++){ F.sp[i]=w.m(i&1)-1-F.sp[i]; if(!w.bare(i)) F.lp[i]=w.m(!(i&1))-1-F.lp[i]; } return F; }
static Dem flipD(const W&w,Dem d){ d.t=w.m(d.v.side())-1-d.t; d.f=turn(d.f,w.m(1)); d.l=turn(d.l,w.m(w.L&1)); return d; }
static Lab revL(Lab F){ std::reverse(F.sp.begin()+1,F.sp.end()); std::reverse(F.lp.begin()+1,F.lp.end()); return F; }
// plain search: fill the smallest or the largest missing sum, whichever has fewer ways; random order, restarts
struct Find{ const W&w; const Dem&d; G&r; int N,n; vector<int> p,side,occ[2]; vector<char> used; vector<vector<int>> nb; long bud; // node 2i spine step i, 2i+1 leaf
  Find(const W&w_,const Dem&d_,G&r_):w(w_),d(d_),r(r_){ N=2*w.L+2; n=w.n(); side.assign(N,-1); nb.resize(N); for(int i=1;i<=w.L;i++){ side[2*i]=i&1; if(!w.bare(i)){ side[2*i+1]=!(i&1); nb[2*i].push_back(2*i+1); nb[2*i+1].push_back(2*i);} if(i>1){ nb[2*i].push_back(2*i-2); nb[2*i-2].push_back(2*i);} } }
  bool may(int x,int q){ if(q<0||q>=(int)occ[side[x]].size()||occ[side[x]][q]>=0) return false; int vn=2*d.v.s+d.v.leaf; if(x==vn) return q==d.t; if(side[x]==d.v.side()&&q==d.t) return false; if(x==2&&!meets(d.f,q,w.m(1))) return false; if(x==2*w.L&&!meets(d.l,q,w.m(w.L&1))) return false; return true; }
  int put(int x,int q){ if(!may(x,q)) return -1; int c=0; for(int y:nb[x]) if(p[y]>=0){ if(used[p[y]+q]){ for(int z:nb[x]){ if(z==y) break; if(p[z]>=0) used[p[z]+q]=0; } return -1; } used[p[y]+q]=1; c++; } p[x]=q; occ[side[x]][q]=x; return c; }
  void take(int x){ int q=p[x]; p[x]=-1; occ[side[x]][q]=-1; for(int y:nb[x]) if(p[y]>=0) used[p[y]+q]=0; }
  void ways(int s,vector<std::array<int,4>>&o){ o.clear(); for(int i=0;i<w.m(0)&&i<=s;i++){ int j=s-i; if(j>=w.m(1)) continue; int a=occ[0][i],b=occ[1][j]; if(a>=0&&b>=0) continue; if(a>=0){ for(int y:nb[a]) if(p[y]<0&&may(y,j)) o.push_back({y,j,-1,0}); } else if(b>=0){ for(int y:nb[b]) if(p[y]<0&&may(y,i)) o.push_back({y,i,-1,0}); }
      else for(int x=2;x<N;x++) if(side[x]==0&&p[x]<0&&may(x,i)) for(int y:nb[x]) if(p[y]<0&&may(y,j)) o.push_back({x,i,y,j}); } }
  bool go(int left){ if(!left) return true; if(--bud<0) return false; int lo=0,hi=n-2; while(used[lo]) lo++; while(used[hi]) hi--; vector<std::array<int,4>> o,q; ways(lo,o); if(o.empty()) return false; if(hi>lo){ ways(hi,q); if(q.empty()) return false; if(q.size()<o.size()) o.swap(q); } std::shuffle(o.begin(),o.end(),r);
    for(auto&m:o){ int c=put(m[0],m[1]); if(c<0) continue; if(m[2]<0){ if(go(left-c)) return true; } else { int c2=put(m[2],m[3]); if(c2>=0){ if(go(left-c-c2)) return true; take(m[2]); } } take(m[0]); if(bud<0) return false; } return false; }
  bool run(Lab&F,int tries,long B){ for(int k=0;k<tries;k++){ p.assign(N,-1); occ[0].assign(w.m(0),-1); occ[1].assign(w.m(1),-1); used.assign(n,0); bud=B; int x=2*d.v.s+d.v.leaf; if(put(x,d.t)<0) return false; if(go(n-1)){ F.sp.assign(w.L+1,-1); F.lp=F.sp; for(int i=1;i<=w.L;i++){ F.sp[i]=p[2*i]; if(!w.bare(i)) F.lp[i]=p[2*i+1]; } return true; } if(bud>=0) return false; } return false; } };

struct Stat{ long srch=0,joins=0,big=0,case3=0,cutsOK=0; };
static bool solve(const W&w,Dem d,Lab&F,G&r,Stat&S,int o,int depth);
// proof of Lemma 1, v right of the cut c. The demand is allowed.
static bool lemma1(const W&w,Dem d,int c,Lab&F,G&r,Stat&S,int o,int depth,bool must){ int L=w.L; W x=w.sub(1,c),y=w.sub(c+1,L); int R=d.v.side(),P=c&1,Q=!P; int Rx=w.k[c][R],Ry=w.m(R)-Rx,Px=w.k[c][P],Qy=w.m(Q)-w.k[c][Q]; int inv=0; if(d.t<Rx){ d=flipD(w,d); inv^=1; } BR="lemma 1"; A(d.t>=Rx);
  for(int round=0;;round++){ A(round<2); int t1=d.t-Rx; V vy{d.v.s-c,d.v.leaf}; Wish ly=d.l; if(ly.on) ly.par=(ly.par+w.k[c][L&1])&1; auto dy=[&](int pi){ Wish u; u.on=true; u.par=pi; u.notlast=true; return Dem{vy,t1,u,ly}; }; V zx{c,false};
    auto okx=[&](int dep){ return allowed(x,zx,Px-1-dep,d.f,Wish()); }; auto oky=[&](int pi){ Dem q=dy(pi); return allowed(y,vy,q.t,q.f,q.l); };
    int first=r()&1,pi=-1; bool x0=okx(2),x1=okx(3); // depths 2 and 3 are not extreme: allowed by parity only (Px >= 7)
    if(Qy-Px==6){ pi=(Qy-6)&1?0:1; A(x0&&x1&&oky(pi)); } else if(x0&&x1){ for(int k=0;k<2&&pi<0;k++) if(oky(first^k)) pi=first^k; A(pi>=0); }
    else { A(x0!=x1); int p0=x0?0:1; if(oky(p0)) pi=p0; else { bool fo; Dem q=dy(p0); allowed(y,vy,q.t,q.f,q.l,&fo); A(fo&&t1==0&&Ry>=Rx+2&&round==0); d=flipD(w,d); inv^=1; S.case3++; continue; } }
    Lab Y,X; if(!solve(y,dy(pi),Y,r,S,(o+c)&1,depth+1)){ if(must) A(!"y not built"); return false; } int dep=Y.sp[1]; BR="lemma 1"; A(dep<=Qy-6&&dep<=Px-1&&(dep&1)==pi); A(okx(dep)); if(!solve(x,Dem{zx,Px-1-dep,d.f,Wish()},X,r,S,o,depth+1)){ if(must) A(!"x not built"); return false; }
    F.sp.assign(L+1,-1); F.lp=F.sp; for(int i=1;i<=L;i++){ if(i<=c){ F.sp[i]=X.sp[i]; F.lp[i]=X.lp[i]; } else { int p=i&1; F.sp[i]=Y.sp[i-c]+w.k[c][p]; if(!w.bare(i)) F.lp[i]=Y.lp[i-c]+w.k[c][!p]; } } S.joins++; if(inv) F=flipL(w,F); return true; } }
static Dem revD(const W&w,const Dem&d){ return Dem{V{w.L+1-d.v.s,d.v.leaf},d.t,d.l,d.f}; }
static bool viaCut(const W&w,const W&wr,const Dem&d,bool rev,int c,Lab&F,G&r,Stat&S,int o,int depth,bool must){ if(!rev) return lemma1(w,d,c,F,r,S,o,depth,must); if(!lemma1(wr,revD(w,d),c,F,r,S,(w.L+1-o)&1,depth,must)) return false; F=revL(F); return true; }
static bool solve(const W&w,Dem d,Lab&F,G&r,Stat&S,int o,int depth){ int n=w.n(); if(d.v.s==1)d.f.on=false; if(d.v.s==w.L)d.l.on=false; BR="solve"; A(inclass(w.a,o)); if(!allowed(w,d.v,d.t,d.f,d.l)) return false; bool ok=false;
  if(n>=98){ W wr=w.rev(); Named N=theCut(w,wr,d.v,o); bool rev; int c; asLeft(w,wr,d.v,N,rev,c); int nx=(rev?wr:w).k[c][0]+(rev?wr:w).k[c][1]; BR="sizes"; A(nx>=31&&n-nx>=31); { const W&u=rev?wr:w; for(int p=0;p<2;p++) A(u.k[c][p]>=10&&u.m(p)-u.k[c][p]>=10); } A(U(rev?wr:w,rev?V{w.L+1-d.v.s,d.v.leaf}:d.v,c)==0); S.big++; ok=viaCut(w,wr,d,rev,c,F,r,S,o,depth,true); }
  else { if(n>=40){ W wr=w.rev(); vector<std::array<int,3>> cs; for(int rev=0;rev<2;rev++){ const W&u=rev?wr:w; V v=rev?V{w.L+1-d.v.s,d.v.leaf}:d.v; for(int c=1;c<w.L;c++){ int nx=u.k[c][0]+u.k[c][1]; bool z=nx>=18&&n-nx>=18; for(int p=0;p<2;p++) if(u.k[c][p]<7||u.m(p)-u.k[c][p]<7) z=false; if(z&&U(u,v,c)==0) cs.push_back({abs(2*nx-n),rev,c}); } } std::sort(cs.begin(),cs.end());
      for(size_t i=0;i<cs.size()&&i<12&&!ok;i++) ok=viaCut(w,wr,d,cs[i][1],cs[i][2],F,r,S,o,depth,false); }
    if(!ok){ Find q(w,d,r); if(n<31) ok=q.run(F,150,300); else { ok=q.run(F,400,300)||q.run(F,1500,2000)||q.run(F,3000,20000); if(!ok&&depth==0) fprintf(stderr,"search gave up: %s step %d leaf %d place %d\n",w.a.c_str(),d.v.s,d.v.leaf,d.t); } if(ok) S.srch++; } }
  if(ok){ BR="labelling"; A(good(w,F,d)); } return ok; }

static bool dump=false; static bool near=false; // NEAR=1: only nodes near the balance point or near an end
int main(int ac,char**av){ if(ac<6) return 1; string mode=av[1];
  if(mode=="one"){ W w{string(av[2])}; auto wi=[&](int k){ Wish x; x.on=k<4; x.par=k&1; x.notlast=k>>1&1; return x; }; Dem d{V{atoi(av[3]),atoi(av[4])!=0},atoi(av[5]),wi(atoi(av[6])),wi(atoi(av[7]))}; G r(5); Find q(w,d,r); Lab F; long B=4000000000L; bool ok=q.run(F,1,B); printf("%s step %d leaf %d place %d wishes %s %s: allowed %d, %s after %ld states\n",av[2],d.v.s,(int)d.v.leaf,d.t,av[6],av[7],(int)allowed(w,d.v,d.t,d.f,d.l),ok?"FOUND":q.bud>=0?"IMPOSSIBLE (search complete)":"gave up",B-q.bud); return 0; } near=getenv("NEAR")!=nullptr; dump=getenv("DUMP")!=nullptr; if(getenv("SUR")) SURP=atoi(getenv("SUR")); long N=atol(av[2]); unsigned long seed=atol(av[3]); int lo=atoi(av[4]),hi=atoi(av[5]); long words=0,pairs=0,fail=0,big=0,built=0,not_=0,mirr=0; int mn=1<<30,mxn=0; Stat T; double t0=omp_get_wtime();
  #pragma omp parallel for schedule(dynamic,16) reduction(+:words,pairs,fail,big,built,not_,mirr)
  for(long i=0;i<N;i++){ G r(seed*1000003+i); int o=r()&1; string a; int n=lo+r()%(hi-lo+1); do a=rword(n,r,o); while(a.empty()); W w(a),wr=w.rev(); words++; std::map<string,long> lc; int mg[2]={0,0};
    try{ if(mode=="cuts"){ int o2=(w.L+1-o)&1; (void)o2; for(int s=1;s<=w.L;s++) for(int lf=0;lf<(w.bare(s)?1:2);lf++){ V v{s,(bool)lf}; if(near){ int R=v.side(),q=2*w.k[s][R]-w.m(R); if(abs(q)>7&&s>2&&s<w.L-1) continue; } pairs++; Named M=theCut(w,wr,v,o); bool rev; int c; asLeft(w,wr,v,M,rev,c); const W&u=rev?wr:w; V x=rev?V{w.L+1-s,(bool)lf}:v; mirr+=M.mirrored; int why=U(u,x,c); BR=M.tag.c_str(); if(why){ fail++; fprintf(stderr,"U%d FAILS %s step %d leaf %d cut %d %s\n",why,a.c_str(),s,lf,c,M.tag.c_str()); }
          int gg=abs(2*u.k[c][x.side()]-u.m(x.side())); bool onO=v.side()==o; mg[onO]=std::max(mg[onO],gg); if(w.n()>=98){ int nx=u.k[c][0]+u.k[c][1]; if(nx<31||w.n()-nx<31){ fail++; fprintf(stderr,"SMALL %s\n",a.c_str()); } } lc[M.tag]++; } }
      else { int nn=w.n(); vector<Dem> D; for(int k=0;k<4;k++){ V v; v.s=1+r()%w.L; if(near&&r()%4){ int c0=0,R=r()&1; while(c0<w.L&&2*w.k[c0+1][R]<=w.m(R)) c0++; v.s=c0-1+r()%5; } if(r()%8==0) v.s=r()%2?1+r()%2:w.L-r()%2; v.leaf=!w.bare(v.s)&&r()%2; int m=w.m(v.side()); int t=r()%6==0?(r()%2?0:m-1):r()%m; Wish f,l; f.on=l.on=true; f.par=r()&1; l.par=r()&1; f.notlast=r()&1; l.notlast=r()&1; if(v.s==1)f.on=false; if(v.s==w.L)l.on=false; if(!allowed(w,v,t,f,l)){ k--; if(r()%50==0) break; continue; } D.push_back({v,t,f,l}); }
        for(auto&d:D){ pairs++; Stat S; Lab F; bool ok=solve(w,d,F,r,S,o,0); if(ok&&good(w,F,d)) built++; else not_++;
          #pragma omp critical
          { if(ok&&dump){ printf("LAB %s %d %d %d |",w.a.c_str(),d.v.s,(int)d.v.leaf,d.t); for(int i=1;i<=w.L;i++) printf(" %d",F.sp[i]); printf(" |"); for(int i=1;i<=w.L;i++) if(!w.bare(i)) printf(" %d",F.lp[i]); puts(""); } T.srch+=S.srch; T.joins+=S.joins; T.big+=S.big; T.case3+=S.case3; mn=std::min(mn,nn); mxn=std::max(mxn,nn); } } } }
    catch(int){ fail++;
      #pragma omp critical
      fprintf(stderr,"  word %s o %d\n",a.c_str(),o); }
    #pragma omp critical
    { for(auto&q:lc) cnt[q.first]+=q.second; for(int k=0;k<2;k++) maxg[k]=std::max(maxg[k],mg[k]); } }
  if(mode=="cuts"){ printf("%d to %d nodes: words %ld pairs %ld (mirrored %ld) failures %ld, largest |R_x-R_y| %d (v on E) %d (v on O), %zu branches, %.0fs\n",lo,hi,words,pairs,mirr,fail,maxg[0],maxg[1],cnt.size(),omp_get_wtime()-t0); if(ac>6) for(auto&q:cnt) printf("  %-16s %ld\n",q.first.c_str(),q.second); }
  else printf("%d to %d nodes: words %ld demands %ld built and tested %ld not built %ld failures %ld | cuts by section 4 %ld, joins %ld, pieces by search %ld, demand turned (case 3) %ld, %.0fs\n",mn,mxn,words,pairs,built,not_,fail,T.big,T.joins,T.srch,T.case3,omp_get_wtime()-t0);
  return fail||not_; }
