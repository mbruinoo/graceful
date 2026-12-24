// Lemma 2 for all sizes at once. Own finite reduction (see tools/meet/referee/wide_A.md sect. 3):
// 16 letters around the balance point c0 (8 before, 8 after), a far part of >= 5 letters on each side kept only as a state.
// win run            : all combinations;  win test K : K random words compared with the literal rule of cut.h
#include "cut.h"
const int T0=-14; // surpluses at or below T0 are kept as T0
struct St{ int8_t nx;  // label (0=E,1=O) of the step next to the far part
  int8_t a;            // end letter
  int8_t h;            // an interior 0 other than v
  int8_t sg;           // #0(O)-#0(E), end letter included, cut off at T0
  int8_t m, tz;        // largest surplus of a stretch that touches the window; bare letters touching the window (0..2)
  int8_t v, vr, vl, vi, ti; // v inside? side label, leaf?, interior bare?, tight shape at the far end so far?
  auto tie_()const{return tie(nx,a,h,sg,m,tz,v,vr,vl,vi,ti);} bool operator<(const St&o)const{return tie_()<o.tie_();}};
static bool app(St&s,int letter){ int lab=s.nx; if(!letter){ if(++s.tz>2)return false; s.sg=max<int>(T0,s.sg+(lab?1:-1)); s.m=max(0,s.m+(lab?1:-1)); if(s.m>1)return false; s.h=1;s.ti=0;}else s.tz=0; s.nx=!lab;return true;}
// state of a far part given literally (from the end inwards), first step labelled l0; v at step st (or -1)
static bool make(const Word&w,int l0,int st,bool lf,St&s){ if(!w.at(0)&&!w.at(1)&&!w.at(2))return false; s={(int8_t)(!l0),(int8_t)w.at(0),0,(int8_t)(w.at(0)?0:(l0?1:-1)),0,(int8_t)(w.at(0)?0:1),0,0,0,0,0};
  for(int i=1;i<w.L;i++){bool h=s.h;if(!app(s,w.at(i)))return false;if(i==st&&!lf)s.h=h;} if(st>=0){s.v=1;int lab=(l0+st)&1;s.vl=lf;s.vr=lf?!lab:lab;s.vi=!lf&&st>0&&!w.at(st);
    Word z=w;z.b|=3ull<<w.L;z.L+=2;s.ti=tightL(z,st,lf);} return true;}
static set<St> allStates(){ set<St> S;vector<St> q;auto push=[&](const St&s){if(S.insert(s).second)q.push_back(s);};
  for(int l0=0;l0<2;l0++)for(int b=0;b<32;b++){Word w{5,(u64)b};St s;for(int st=-1;st<5;st++)for(int lf=0;lf<2;lf++){if(st<0&&lf)continue;if(st>=0&&lf&&!w.at(st))continue;if(make(w,l0,st,lf,s))push(s);}}
  while(!q.empty()){St s=q.back();q.pop_back();for(int l=0;l<2;l++){St t=s;if(app(t,l))push(t); if(!s.v){int lab=s.nx; t=s;bool h=s.h;if(app(t,l)){t.v=1;t.ti=0;t.vl=0;t.vr=lab;t.vi=!l;if(!l)t.h=h;push(t);if(l){t.vl=1;t.vr=!lab;t.vi=0;push(t);}}}}} return S;}
struct Pic{ St A,B;int win; int R; int vi,vl; }; // vi = window index of v or -1; win bit i = letter; label of window step i = A.nx ^ (i&1)
static Pic mirror(const Pic&p){Pic q=p;swap(q.A,q.B);q.win=0;for(int i=0;i<16;i++)if(p.win>>i&1)q.win|=1<<(15-i);if(p.vi>=0)q.vi=15-p.vi;return q;}
// left cut with k window letters in x (4..12), balance g=R_x-R_y there; returns usable
static bool evalLeft(const Pic&p,int k,int g){ if(g>0)return false; if(p.A.v)return false; if(p.vi>=0&&p.vi<k+1)return false; int W=p.win;auto at=[&](int i){return W>>i&1;};auto lab=[&](int i){return (p.A.nx^i)&1;};
  int P=lab(k-1),Q=!P; int sx=p.A.sg,sy=p.B.sg; bool xf=p.A.h,yf=p.B.h; for(int i=0;i<k;i++)if(!at(i)){sx+=lab(i)?1:-1;if(i<k-1)xf=true;} for(int i=k;i<16;i++)if(!at(i)){sy+=lab(i)?1:-1;if(i>k&&!(i==p.vi&&!p.vl))yf=true;}
  int m=p.R==P?((Q?sy:-sy)-g):(-g+(Q?sx:-sx)); if(m>6)return false;
  bool tl=false,tr=p.B.v&&p.B.ti; if(tr)for(int i=k+1;i<16;i++)if(!at(i))tr=false;
  if(p.vi==k+1){ if(p.vl){for(int r=1;r<=2;r++){bool ok=!p.B.h;for(int i=k+1;i<16;i++)if((at(i)==0)!=(i>=k+2&&i<k+2+r))ok=false;tl|=ok;}} else if(!at(k+1)){bool ok=!p.B.h;for(int i=k+1;i<16;i++)if((at(i)==0)!=(i<k+3))ok=false;tl=ok;}}
  if(m==6&&!(xf&&yf&&!tl&&!tr))return false; bool zl=at(k-1),ul=at(k); bool vint=p.B.v?p.B.vi:(!p.vl&&!at(p.vi));
  if(!(xf||zl||!p.A.a))return false; if(!(yf||ul||(!p.B.a&&!vint)))return false;
  if(p.A.a&&!zl&&!p.A.h){for(int r=1;r<=2;r++){bool ok=true;for(int i=0;i<k-1;i++)if((at(i)==0)!=(i>=k-1-r))ok=false;if(ok)return false;}}
  if(tl)return false; if(tr&&!(ul&&(xf||g<=-2)))return false; return true;}
// g at window index 8 is g0; g(k)
static void gs(const Pic&p,int g0,int*G){G[8]=g0;auto add=[&](int i){int l=(p.A.nx^i)&1;return (l==p.R||(p.win>>i&1))?2:0;};for(int k=9;k<=16;k++)G[k]=G[k-1]+add(k-1);for(int k=7;k>=0;k--)G[k]=G[k+1]-add(k);}
static int best(const Pic&p,int g0,const Pic&q){int G[17];gs(p,g0,G);int b=99;for(int k=4;k<=12;k++){int ag=abs(G[k]);if(ag>=b)continue;if(evalLeft(p,k,G[k])||evalLeft(q,16-k,-G[k]))b=ag;}return b;}
int main(int c,char**a){ auto S=allStates();printf("far states: %zu\n",S.size());
  if(string(a[1])=="test"){ int K=atoi(a[2]);Rng r(atoi(a[3]));long cmp=0,yes=0,diff=0,miss=0,nocut=0,pairs=0;for(int z=0;z<K;z++){ // random word of U
      int n=66+r.below(120);int dens=1+r.below(9),e=r.below(2);Word w{0,0};int cnt=0,sur=0,tz=0;while(cnt<n&&w.L<62){int l=r.below(10)>=dens;int lab=(w.L&1)^e;if(!l){int ns=w.L?max(0,sur+(lab?1:-1)):0;if(tz==2||ns>1)l=1;else{sur=ns;tz++;}}if(l){tz=0;w.b|=1ull<<w.L;}w.L++;cnt+=1+l;} if(cnt<65)continue;Word wr=rev(w);if(!inU(w)){printf("generator\n");return 1;} Pref P,PR;pref(w,P);pref(wr,PR);
      for(int st=0;st<w.L;st++)for(int lf=0;lf<=w.at(st);lf++){int R=((st&1)^lf);int tot=P.s[w.L][R];int c0=0;while(c0<w.L&&2*P.s[c0+1][R]<=tot)c0++;int i0=c0-8;if(i0<5||w.L-(c0+8)<5){printf("short far part n=%d %s\n",cnt,str(w).c_str());continue;}pairs++;
        Pic p;p.R=R^e;p.win=(w.b>>i0)&0xffff;p.vi=(st>=i0&&st<i0+16)?st-i0:-1;p.vl=lf;Word A=sub(w,0,i0),B=rev(sub(w,i0+16,w.L-i0-16));if(!make(A,e,st<i0?st:-1,lf,p.A)||!make(B,(w.L-1+e)&1,st>=i0+16?w.L-1-st:-1,lf,p.B)){printf("state?\n");return 1;}
        if(!S.count(p.A)||!S.count(p.B))miss++; int G[17];gs(p,2*P.s[c0][R]-tot,G);Pic q=mirror(p);bool any=false;for(int k=4;k<=12;k++){bool l1=usable({w,st,(bool)lf},i0+k,P),l2=evalLeft(p,k,G[k]);bool r1=usable({wr,w.L-1-st,(bool)lf},w.L-i0-k,PR),r2=evalLeft(q,16-k,-G[k]);cmp+=2;yes+=l1+r1;if((l2&&!l1)||(r2&&!r1)||(l1&&!l2&&p.A.sg>T0&&p.B.sg>T0)||(r1&&!r2&&p.A.sg>T0&&p.B.sg>T0)){diff++;if(diff<5)printf("DIFF %s st %d lf %d k %d %d%d%d%d\n",str(w).c_str(),st,lf,k,l1,l2,r1,r2);}any|=l1|r1;}nocut+=!any;}}
    printf("words %d pairs %ld comparisons %ld usable %ld differences %ld states missing %ld pairs without cut %ld\n",K,pairs,cmp,yes,diff,miss,nocut);return 0;}
  // group: tz only matters for 000 across the seam
  vector<int> wins[2];for(int e=0;e<2;e++)for(int w=0;w<65536;w++){int tz=0,m=0;bool ok=true;for(int i=0;i<16&&ok;i++){int lab=e^(i&1);if(!(w>>i&1)){if(++tz>2)ok=false;m=max(0,m+(lab?1:-1));if(m>1)ok=false;}else tz=0;}if(ok)wins[e].push_back(w);}
  printf("windows %zu + %zu\n",wins[0].size(),wins[1].size()); long states=0,none=0;map<int,long> hist;
  for(int e=0;e<2;e++){
   #pragma omp parallel
   {long st=0,no=0;long H[100]={0};
    #pragma omp for schedule(dynamic,8)
    for(size_t wi=0;wi<wins[e].size();wi++){int W=wins[e][wi];int lz=0,rz=0;while(!(W>>lz&1))lz++;while(!(W>>(15-rz)&1))rz++; int nB=e; // label of the step after the window = label of index 16 = e
      auto key=[&](St s){s.tz=0;return s;};set<St> As,Bs;for(auto&s:S){if(s.nx==e&&s.tz+lz<=2)As.insert(key(s));if(s.nx==(e^1)&&s.tz+rz<=2)Bs.insert(key(s));} (void)nB;
      // stretches: prefix maxima, suffix maxima, total
      int pm=0,s0=0,sm=0;for(int i=0;i<16;i++)if(!(W>>i&1)){s0+=((e^i)&1)?1:-1;pm=max(pm,s0);}int s1=0;for(int i=15;i>=0;i--)if(!(W>>i&1)){s1+=((e^i)&1)?1:-1;sm=max(sm,s1);}
      for(auto&A:As){if(A.m+pm>1)continue;for(auto&B:Bs){if(B.m+sm>1||A.m+B.m+s0>1||(A.v&&B.v))continue;
        Pic p;p.A=A;p.B=B;p.win=W;for(int vi=-1;vi<16;vi++){if((vi<0)!=(A.v||B.v))continue;for(int vl=0;vl<2;vl++){if(vi<0?vl!=(A.v?A.vl:B.vl):(vl&&!(W>>vi&1)))continue;p.vi=vi;p.vl=vl;p.R=vi<0?(A.v?A.vr:B.vr):((e^vi^vl)&1);
          if(!((((e^8)&1)==p.R)||(W>>8&1)))continue; Pic q=mirror(p);for(int g0=-1;g0<=0;g0++){st++;int b=best(p,g0,q);H[b]++;if(b==99){no++;
            #pragma omp critical
            {static int sh=0;if(sh++<20)printf("NO CUT e %d win %s A(a%d h%d sg%d v%d) B(a%d h%d sg%d v%d) vi %d vl %d g0 %d\n",e,str(Word{16,(u64)W}).c_str(),A.a,A.h,A.sg,A.v,B.a,B.h,B.sg,B.v,vi,vl,g0);}}}}}}}}
    #pragma omp critical
    {states+=st;none+=no;for(int i=0;i<100;i++)if(H[i])hist[i]+=H[i];}}
   printf("label %d done: states %ld without a cut %ld\n",e,states,none);fflush(stdout);}
  for(auto&h:hist)printf(" |g|=%d: %ld",h.first,h.second);puts("");}
