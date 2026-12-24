// Lemma 2 for surplus 2 (SURPLUS2.md section 4).  Reader B's program notes/proofs/check_wide/lemma2.cpp with the changed branches (numbers 71 to 85); usable() is unchanged.
// Lemma 2: the cut that the text names (section 4), and U1..U5 tested from their wording.
// lemma2 Lmin Lmax            all words of the class with that many letters
// lemma2 Lmin Lmax random K   K random words (few bare steps in half of them)
#define MX 400
#include "../../notes/proofs/check_wide/wide.h"
static const int BE=getenv("BETA")?atoi(getenv("BETA")):2;
static bool inS(const str&w){if(w.find("000")!=str::npos)return false;for(int O=0;O<2;O++){int d=0;bool ok=true;for(int i=1;i+1<(int)w.size()&&ok;i++)if(w[i]=='0'){d=std::max(0,d+((i&1)==O?1:-1));if(d>BE)ok=false;}if(ok)return true;}return false;}
#include <omp.h>
#include <atomic>
// literal test. Cut after step c (1-based); right=false: v beyond the cut; right=true: v before it (then everything is read backwards)
int why; 
#pragma omp threadprivate(why)
bool usable(const str&w,int v,int c,bool right){
  if(right){str m(w.rbegin(),w.rend());Tree T(w),M(m);int L=T.L;int mv=v<L?L-1-v:M.lf[L-1-T.step[v]];return usable(m,mv,L-c,false);}
  Tree T(w);int L=T.L;int s=T.step[v]+1;why=9;if(c<1||c>L-1||s<c+2)return false;
  int cnt[2][2]={{0,0},{0,0}};for(int x=0;x<T.n;x++)cnt[T.step[x]+1<=c?0:1][T.side[x]]++;
  int R=T.side[v],P=(c-1)&1,Q=1-P;
  str x=w.substr(0,c),y=w.substr(c);Tree X(x),Y(y);int vy=v<L?v-c:Y.lf[s-1-c];
  auto isfree=[&](const str&p,int avoid){for(int i=1;i+1<(int)p.size();i++)if(p[i]=='0'&&i!=avoid)return true;return false;};
  bool fx=isfree(x,-1),fy=isfree(y,vy<Y.L?vy:-1);
  Allow AY(y,vy),AX(x,X.L-1);bool ty=AY.tight();
  for(int i=0;i<2;i++)for(int j=0;j<2;j++)if(cnt[i][j]<7){why=7;}
  bool small=why==7;why=1;if(!(cnt[0][R]<=cnt[1][R]))return false;
  why=2;int miss=cnt[1][Q]-cnt[0][P];if(!(miss<=5||(miss==6&&fx&&fy&&!ty)))return false;
  why=3;if(!(x.back()=='1'||fx||x[0]=='0'))return false;
  why=4;bool vint=vy<Y.L&&y[vy]=='0'&&vy<Y.L-1;if(!(y[0]=='1'||fy||(y.back()=='0'&&!vint)))return false;
  why=5;if(AX.tight()&&x[0]!='0')return false;
  why=6;if(ty){if(y[0]!='1')return false;bool far=AY.shR!=0;if(!fx&&!(far&&cnt[1][R]>=cnt[0][R]+2))return false;}
  why=small?7:0;return true;}
inline int U0(const str&w,int v){Tree T(w);return T.step[v];}
struct Cut{int c;bool right;int br;};
// the choice of the text. 1-based steps; O = parity of the O-steps
Cut choose(const str&w0,int L,int s,bool leaf,int Opar){
  auto B0=[&](int i){return w0[i-1]=='0';};                       // bare
  auto onE=[&](int i){return (i&1)!=Opar;};
  auto sur=[&](int i,int j){int t=0;for(int k=i;k<=j;k++)if(B0(k))t+=onE(k)?-1:1;return t;};
  bool vE=onE(s)!=leaf;bool vb=!leaf&&B0(s)&&s>1&&s<L;
  auto put=[&](int k){return onE(k)==vE||!B0(k);};               // step k has a node on R
  std::vector<int> g(L+1);int tot=0;for(int k=1;k<=L;k++)tot+=put(k);g[0]=-tot;for(int k=1;k<=L;k++)g[k]=g[k-1]+(put(k)?2:0);
  int c0=0;for(int k=0;k<=L;k++)if(g[k]<=0)c0=k;
  if(s<=c0)return {-1,false,0};                                   // to be mirrored
  auto zl=[&](int i,int j){for(int k=std::max(2,i);k<=std::min(j,L-1);k++)if(B0(k)&&!(vb&&k==s))return true;return false;}; // interior bare step in i..j, v aside
  // kills of a left cut c
  auto K1=[&](int c){return !B0(1)&&B0(c)&&(!zl(2,c-1)||(B0(c-1)&&!zl(2,c-2)));};
  auto K2=[&](int c){return B0(c+1)&&!zl(c+2,L-1)&&(!B0(L)||vb);};
  auto K3=[&](int c){ if(s!=c+2)return false;bool t;
    if(leaf)t=B0(s+1)&&!zl(s+2+(B0(s+2)?1:0),L-1); else t=vb&&B0(s+1)&&!zl(s+2,L-1);
    return t&&(B0(c+1)||!zl(2,c-1));};
  auto fart=[&](int c)->bool{ // y tight at the far end
    int r=0;if(leaf&&s==L){while(B0(L-1-r)&&r<3)r++;return r<=2&&!zl(c+2,L-1-r);}
    if(!leaf&&s==L&&B0(L)){while(B0(L-1-r)&&r<3)r++;return (r==1||r==2)&&!zl(c+2,L-1-r);}
    if(leaf&&s==L-1){while(B0(L-2-r)&&r<3)r++;return (r==1||r==2)&&!zl(c+2,L-2-r);}
    if(vb&&s==L-1&&B0(L-2))return !zl(c+2,L-3);
    return false;};
  auto K4=[&](int c){return fart(c)&&(B0(c+1)||(!zl(2,c-1)&&-g[c]<=1));};
  // kills of a right cut c (piece without v: c+1..L)
  auto K1r=[&](int c){int z=c+1;return !B0(L)&&B0(z)&&(!zl(z+1,L-1)||(B0(z+1)&&!zl(z+2,L-1)));};
  auto K2r=[&](int c){return B0(c)&&!zl(2,c-1)&&(!B0(1)||vb);};
  auto K3r=[&](int c){ if(s!=c-1)return false;bool t;
    if(leaf)t=B0(s-1)&&!zl(2,s-2-(B0(s-2)?1:0)); else t=vb&&B0(s-1)&&!zl(2,s-2);
    return t&&(B0(c)||!zl(c+2,L-1));};
  int s0=-g[c0],e=onE(c0)?c0:c0-1,sg=-g[e];
  int X=sur(1,s-1),Y=sur(s+1,L);
  auto Lc=[&](int c,int b){return Cut{c,false,b};};auto Rc=[&](int c,int b){return Cut{c,true,b};};
  if(vE&&!(leaf&&s==c0+1)){ // 4a
    if(sg+sur(e+1,L)==6&&!zl(2,e-1)&&!K1(e)){ if(s>=e+3)return Lc(e+1,71); if(!K2r(s+1))return Rc(s+1,72); return Rc(s+2,73);}
    if(!K1(e)&&!K2(e)&&!K3(e)&&!K4(e))return Lc(e,1);
    if(K1(e)){int r=B0(e-1)?2:1;
      if(sg<=1){ if(r==2)return Lc(e-3,2);
        if(!K2(e-1)&&!K4(e-1))return Lc(e-1,3); return Lc(e-2,4);}
      if(s>=e+3){ if(!K2(e+1)&&!K3(e+1)&&!K4(e+1))return Lc(e+1,5); return Lc(r==1?e-1:e-2,r==1?6:7);}
      if(!K1r(s+1))return Rc(s+1,8); return Lc(r==1?e-1:e-2,r==1?9:10);}
    if(K2(e)||(K4(e)&&B0(e+1))){
      int m=sg+4-B0(e)-B0(e-1)+sur(e+1,L);
      if(!K1(e-2)&&(m<=5||zl(2,e-3)))return Lc(e-2,11);
      if(!K1(e-1))return Lc(e-1,12);
      return Lc(e-3,13);}
    if(K3(e)){ if(s>=c0+2)return Lc(e-1,14); return Rc(s+2,15);}
    return Lc(e-2,16);}
  if(vE){ // 4b
    int mB=s0+2-B0(s-1)-X,mBr=4-s0-B0(s+1)-Y;
    if(mB<=5&&mBr<=5){
      bool k3=K3(s-2),k3r=K3r(s+1);
      if(!K1(s-2)&&!K2(s-2)&&!k3)return Lc(s-2,20);
      if(!K1r(s+1)&&!K2r(s+1)&&!k3r)return Rc(s+1,21);
      if(k3r)return Lc(s-3,22);
      if(k3){ if(X-B0(s+2)<=s0)return Rc(s+2,23); return Lc(s-3,24);}
      if(!B0(s-3))return Lc(s-3,25); if(!B0(s+3))return Rc(s+2,26); return Lc(s-4,27);}
    if(mB>5){ if(!K1r(s+2))return Rc(s+2,28); if(!K1r(s+1))return Rc(s+1,29); return Rc(s+4,30);}
    if(!K1(s-3))return Lc(s-3,31); if(!K1(s-2))return Lc(s-2,32); return Lc(s-5,33);}
  if(s>=c0+2){ // 4c
    if(sg+sur(1,e)==6&&(!zl(e+2,L-1)||fart(e)))return Lc(e+1,75);
    if(!K1(e)&&!K2(e)&&!K3(e)&&!K4(e))return Lc(e,40);
    if(K1(e))return Lc(e-2,41);
    if(K2(e)||(K4(e)&&B0(e+1))){ if(!K1(e-1))return Lc(e-1,42); if(sg>=2)return Lc(e+1,76); if(!B0(e-2))return Lc(e-2,77); return Lc(e-3,78);}
    if(K3(e))return Lc(e-1,43);
    if(!B0(e))return Lc(e-1,44); return Lc(e-2,45);}
  if(leaf){ // 4d
    if(s0+2+sur(1,s-2)==6){ if(!zl(s,L-1))return Rc(s+1,81); return Lc(s-2,50);}
    if(!K1(s-2)&&!K2(s-2)&&!K3(s-2))return Lc(s-2,50);
    if(K1(s-2))return Lc(s-4,51);
    if(K2(s-2)){ if(!K3r(s+1))return Rc(s+1,52); return Lc(s-3,53);}
    if(B0(s-1)){ return Lc(s-3,83);}
    if(s0+4-B0(s-2)-B0(s-1)-Y<=5)return Lc(s-3,54); return Rc(s+2,55);}
  { // 4e
    int V=vb,mB=s0+2-B0(s-1)-V-Y,mBr=4-s0-B0(s+1)-V-X;
    if(mB<=5&&mBr<=5){
      if(!K1(s-2)&&!K2(s-2)&&!K3(s-2))return Lc(s-2,60);
      if(!K1r(s+1)&&!K2r(s+1)&&!K3r(s+1))return Rc(s+1,61);
      if(K3(s-2))return Rc(s+2,62); if(K3r(s+1))return Lc(s-3,63);
      if(!B0(s-3))return Lc(s-3,64); if(!B0(s+1))return Lc(s-4,85); return Rc(s+2,65);}
    if(mB>5){ if(!K2r(s+2))return Rc(s+2,66); return Rc(s+1,67);}
    if(K1(s-3))return Lc(s-5,68); if(K2(s-3))return Lc(s-2,69); return Lc(s-3,70);}
}
int main(int ac,char**av){int lo=atoi(av[1]),hi=atoi(av[2]);long K=ac>4?atol(av[4]):0;
  std::vector<long> br(100,0);std::atomic<long> small{0};long pairs=0,fail=0,shown=0;int maxg=0;
  auto test=[&](const str&w,std::vector<long>&b,long&p,long&f,int&mg){
    int L=w.size();Tree T(w);
    for(int Op=0;Op<2;Op++){int cur=0,best=0;for(int i=2;i<L;i++)if(w[i-1]=='0'){cur=std::max(0,cur)+((i&1)==Op?1:-1);best=std::max(best,cur);}
      if(best>BE)continue;
      for(int v=0;v<T.n;v++){p++;int s=T.step[v]+1;bool leaf=v>=L;
        Cut q=choose(w,L,s,leaf,Op);str ww=w;int vv=v;
        if(q.c==-1){ww=str(w.rbegin(),w.rend());Tree M(ww);vv=v<L?L-1-v:M.lf[L-s];q=choose(ww,L,L+1-s,leaf,(L+1-Op)&1);}
        bool ok=q.c>0&&usable(ww,vv,q.c,q.right);
        if(q.br>=0&&q.br<100)b[q.br]++;
        if(ok){if(why==7)small++;Tree U(ww);int d=0;for(int x=0;x<U.n;x++)if(U.side[x]==U.side[vv])d+=U.step[x]+1<=q.c?1:-1;bool vO=((s&1)==Op)!=leaf;int q2=std::max(abs(d),mg%100),q3=vO?std::max(abs(d),mg/100):mg/100;mg=q3*100+q2;}
        else{f++;
          #pragma omp critical
          if(shown++<15)printf("FAIL %s step %d %s Opar %d cut %d%s branch %d why U%d\n",ww.c_str(),(vv<L?vv:U0(ww,vv))+1,leaf?"leaf":"node",Op,q.c,q.right?"R":"L",q.br,why);}
      }}};
  for(int L=lo;L<=hi;L++){
    std::vector<str> W;
    if(!K){long N=1L<<L;
      std::vector<std::vector<str>> part(64);
      #pragma omp parallel for schedule(dynamic,1)
      for(int h=0;h<64;h++)for(long i=h*(N/64);i<(h+1)*(N/64);i++){long z=~i&(N-1);if(z&(z>>1)&(z>>2))continue;str s(L,'0');for(int j=0;j<L;j++)if(i>>(L-1-j)&1)s[j]='1';
        str r(s.rbegin(),s.rend());if(s<=r&&inS(s))part[h].push_back(s);}
      for(auto&p:part)for(auto&s:p)W.push_back(s);}
    else{std::mt19937_64 r(L*7919);while((long)W.size()<K){int q=(int[]){50,30,12,5,2}[r()%5];str s(L,'1');for(auto&ch:s)if((int)(r()%100)<q)ch='0';if(r()%2)s[0]="01"[r()%2],s[L-1]="01"[r()%2];
       if(r()%3==0){int a=r()%L,b=std::min<int>(L,a+3+r()%12);for(int i=a;i<b;i++)s[i]="01"[r()%2];}if(inS(s))W.push_back(s);}}
    #pragma omp parallel
    {std::vector<long>b(100,0);long p=0,f=0;int mg=0;
     #pragma omp for schedule(dynamic,50)
     for(size_t i=0;i<W.size();i++)test(W[i],b,p,f,mg);
     #pragma omp critical
     {for(int i=0;i<100;i++)br[i]+=b[i];pairs+=p;fail+=f;maxg=std::max(maxg/100,mg/100)*100+std::max(maxg%100,mg%100);}}
    printf("L=%d words %zu pairs so far %ld failures %ld (pieces with fewer than 7 nodes on a side: %ld) max |R_x-R_y| %d (v on O: %d)\n",L,W.size(),pairs,fail,(long)small,maxg%100,maxg/100);fflush(stdout);}
  printf("branches:");for(int i=0;i<100;i++)if(br[i])printf(" %d:%ld",i,br[i]);puts("");}
