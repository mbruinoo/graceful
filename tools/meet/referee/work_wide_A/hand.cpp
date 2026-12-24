// LEMMA2.md transcribed from its text only (handcut.cpp not opened). choose() follows sections 2 to 5 and names one cut; the literal rule of cut.h then judges it.
// hand all L | hand rand K seed (long words, many of them nearly without bare steps)
#include "cut.h"
struct H{ Word w;int L,s;bool lf;Pref P;int R;bool E0; // steps 1..L; R parity-side of v; "E" = steps with (i&1)==ep
  int ep;bool vE; int z(int i)const{return i>=1&&i<=L&&!w.at(i-1);} bool onE(int i)const{return (i&1)==ep;}
  int g(int c)const{return 2*P.s[c][R]-P.s[L][R];} int sur(int a,int b)const{int t=0;for(int i=a;i<=b;i++)if(z(i))t+=onE(i)?-1:1;return t;}
  int nz(int a,int b,bool skipv)const{int t=0;for(int i=max(a,2);i<=min(b,L-1);i++)if(z(i)&&!(skipv&&i==s&&!lf))t++;return t;}
  bool vb()const{return !lf&&z(s)&&s>1&&s<L;}
  // kills of a left cut c, and of a right cut c, as listed in section 1
  bool K1(int c)const{if(z(1)||!z(c))return false;int r=z(c-1)?2:1;return nz(2,c-r,false)==0;}
  bool K2(int c)const{return z(c+1)&&nz(c+2,L-1,true)==0&&(!z(L)||vb());}
  bool K3(int c)const{if(s!=c+2)return false;int n=nz(c+2,L-1,false);if(lf)return z(s+1)&&n==1+z(s+2);return z(s)&&z(s+1)&&n==2;}
  bool K1r(int c)const{if(z(L)||!z(c+1))return false;int r=z(c+2)?2:1;return nz(c+1+r,L-1,false)==0;}
  bool K2r(int c)const{return z(c)&&nz(2,c-1,true)==0&&(!z(1)||vb());}
  bool K3r(int c)const{if(s!=c-1)return false;int n=nz(2,c-1,false);if(lf)return z(s-1)&&n==1+z(s-2);return z(s)&&z(s-1)&&n==2;}
  bool K4(int c)const{Word y=sub(w,c,L-c);if(!tightR(y,s-1-c,lf))return false;return z(c+1)||(nz(2,c-1,false)==0&&g(c)>=-1);}
};
struct Cut{int c;bool left;const char*why;};
static Cut choose(const H&h){ auto z=[&](int i){return h.z(i);};int s=h.s,L=h.L;int c0=0;for(int c=1;c<L;c++)if(h.g(c)<=0)c0=c;int s0=-h.g(c0);int e=h.onE(c0)?c0:c0-1;int sg=-h.g(e);
  auto l=[](int c,const char*w){return Cut{c,true,w};};auto r=[](int c,const char*w){return Cut{c,false,w};};
  if(h.vE&&(s>=c0+2||!h.lf)){int Y=h.sur(e+1,L),m=sg+Y;bool k1=h.K1(e),k2=h.K2(e),k3=h.K3(e),k4=h.K4(e);if(!k1&&!k2&&!k3&&!k4)return l(e,"2 first");
    if(k1&&!z(e-1)){bool tight=tightR(sub(h.w,e-1,L-e+1),s-e,h.lf);if((!tight&&h.nz(e+1,L-1,true)>0)||(!tight&&z(L)&&!h.vb()))return l(e-1,"2 K1r1 e-1");if(m<=2)return l(e-2,"2 K1r1 e-2");if(s>=c0+2)return l(e+1,"2 K1r1 e+1");return r(s+1,"2 K1r1 s+1");}
    if(k1){if(m<=3)return l(e-2,"2 K1r2 e-2");if(s==e+2)return r(s+1,"2 K1r2 s+1");if(!h.K3(e+1))return l(e+1,"2 K1r2 e+1");return r(e+5,"2 K1r2 e+5");}
    if(k3&&s==c0+1){if(!h.K2r(s+1))return r(s+1,"2 K3 s+1");return r(s+2,"2 K3 s+2");}
    if(k4&&!z(e+1))return l(e-2,"2 K4 e-2");
    int miss=m+4-z(e-1)-z(e);if(!h.K1(e-2)&&(miss<=5||h.nz(2,e-3,false)>0))return l(e-2,"2 K234 e-2");if(!h.K1(e-1))return l(e-1,"2 K234 e-1");return l(e-3,"2 K234 e-3");}
  int X=h.sur(1,s-1),Y=h.sur(s+1,L);
  if(h.vE){int B=s0+2-z(s-1)-X,Bp=4-s0-z(s+1)-Y;bool k1=h.K1(s-2),k2=h.K2(s-2),k3=h.K3(s-2),q1=h.K1r(s+1),q2=h.K2r(s+1),q3=h.K3r(s+1);
    if(B<=5&&Bp<=5){if(!k1&&!k2&&!k3)return l(s-2,"3i B");if(!q1&&!q2&&!q3)return r(s+1,"3i B'");
      if(k1&&q1){if(!z(s-3))return l(s-3,"3i K1K1 A");if(!z(s+3))return r(s+2,"3i K1K1 A'");return l(s-4,"3i K1K1 s-4");} if(k1&&q3)return l(s-3,"3i K1K3 A");
      if(k3&&q1)return X<=1+s0?r(s+2,"3i K3K1 A'"):l(s-3,"3i K3K1 A");if(k2&&q3)return l(s-3,"3i K2K3 A");if(k3&&q2)return r(s+2,"3i K3K2 A'");if(k3&&q3)return l(s-3,"3i K3K3 A");return l(0,"3i CONTRADICTION PAIR");}
    if(B>=6){if(!h.K1r(s+2))return r(s+2,"3ii A'");if(!q1)return r(s+1,"3ii B'");return r(s+4,"3ii s+4");}
    if(!h.K1(s-3))return l(s-3,"3iii A");if(!k1)return l(s-2,"3iii B");return l(s-5,"3iii s-5");}
  if(s>=c0+2){bool k1=h.K1(e),k2=h.K2(e),k3=h.K3(e),k4=h.K4(e);if(k1)return l(e-2,"4 K1");if(!k2&&!k3&&!k4)return l(e,"4 first");if(k2||(k4&&z(e+1)))return l(e-1,"4 K2");if(k3)return l(e-1,"4 K3");return z(e)?l(e-2,"4 K4 zero"):l(e-1,"4 K4");}
  if(h.lf){if(h.K1(s-2))return l(s-4,"5a K1");if(h.K2(s-2))return h.K3r(s+1)?l(s-3,"5a K2 s-3"):r(s+1,"5a K2 s+1");if(!h.K3(s-2))return l(s-2,"5a first");
    if(h.K1r(s+1))return X>=-1-s0?r(s+2,"5a K3K1 s+2"):l(s-3,"5a K3K1 s-3");if(h.K2r(s+1))return s0-Y<=1?l(s-3,"5a K3K2 s-3"):r(s+2,"5a K3K2 s+2");return r(s+1,"5a K3 s+1");}
  int V=z(s);int B=s0+2-z(s-1)-V-Y,Bp=4-s0-z(s+1)-V-X;bool k1=h.K1(s-2),k2=h.K2(s-2),k3=h.K3(s-2),q1=h.K1r(s+1),q2=h.K2r(s+1),q3=h.K3r(s+1);
  if(B<=5&&Bp<=5){if(!k1&&!k2&&!k3)return l(s-2,"5bi B");if(!q1&&!q2&&!q3)return r(s+1,"5bi B'");if(k1&&q1)return z(s-3)?r(s+2,"5bi K1K1 A'"):l(s-3,"5bi K1K1 A");if(k2&&q3)return l(s-3,"5bi K2K3 A");if(k3&&q2)return r(s+2,"5bi K3K2 A'");return l(0,"5bi CONTRADICTION PAIR");}
  if(B>=6)return h.K2r(s+2)?r(s+1,"5bii B'"):r(s+2,"5bii A'");
  if(h.K1(s-3))return l(s-5,"5biii s-5");if(h.K2(s-3))return l(s-2,"5biii B");return l(s-3,"5biii A");}
static map<string,array<long,2>> stat_;static long bigg=0;
static void one(const Word&w,int ep,map<string,array<long,2>>&S,long&bg){Word rw=rev(w);Pref P,Q;pref(w,P);pref(rw,Q);int L=w.L;for(int st=0;st<L;st++)for(int lf=0;lf<=w.at(st);lf++){
    H h;h.w=w;h.L=L;h.s=st+1;h.lf=lf;h.P=P;h.R=(st&1)^lf;h.ep=ep;int c0=0;for(int c=1;c<L;c++)if(h.g(c)<=0)c0=c;
    if(h.s<=c0){h.w=rw;h.P=Q;h.s=L-st;h.R=((L-1-st)&1)^lf;h.ep=(L+1-ep)&1;c0=0;for(int c=1;c<L;c++)if(h.g(c)<=0)c0=c;if(h.s<=c0){S["BALANCE"][1]++;continue;}}
    h.vE=(((h.s&1)==h.ep)!=(bool)lf); Cut k=choose(h);bool ok=false;WV a{h.w,h.s-1,(bool)lf};Word r2=rev(h.w);Pref P2;pref(r2,P2);if(k.c>0&&k.c<L)ok=k.left?usable(a,k.c,h.P):usable(mir(a),L-k.c,P2);
    if(ok&&abs(h.g(k.c))>8)bg++; auto&q=S[k.why];q[0]++;if(!ok){q[1]++;
      #pragma omp critical
      {static int sh=0;if(sh++<12)printf("BAD %s ep %d step %d leaf %d: %s cut %d %s g %d\n",str(h.w).c_str(),h.ep,h.s,lf,k.why,k.c,k.left?"left":"right",k.c>0?h.g(k.c):0);}}}}
static bool okep(const Word&w,int ep){int m=0;for(int i=2;i<w.L;i++)if(!w.at(i-1)){m=max(0,m+((i&1)==ep?-1:1));if(m>1)return false;}return true;}
int main(int c,char**a){long words=0;if(string(a[1])=="all"){SIDE7=false;int L=atoi(a[2]);
   #pragma omp parallel
   {map<string,array<long,2>> S;long bg=0,wd=0;
    #pragma omp for schedule(dynamic,4096)
    for(u64 b=0;b<(1ull<<L);b++){Word w{L,b};u64 q=~b&((1ull<<L)-1);if(q&(q>>1)&(q>>2))continue;for(int ep=0;ep<2;ep++)if(okep(w,ep)){wd++;one(w,ep,S,bg);}}
    #pragma omp critical
    {words+=wd;bigg+=bg;for(auto&x:S)for(int i=0;i<2;i++)stat_[x.first][i]+=x.second[i];}}}
  else{int K=atoi(a[2]);
   #pragma omp parallel
   {map<string,array<long,2>> S;long bg=0,wd=0;
    #pragma omp for schedule(dynamic,256)
    for(int i=0;i<K;i++){Rng r(atol(a[3])*1000003+i);int L=44+r.below(18);int ep=r.below(2);Word w{L,(1ull<<L)-1};int mode=r.below(4);auto Z=[&](int p){if(p>=0&&p<L)w.b&=~(1ull<<p);};
      if(mode<3){int k=r.below(8);for(int j=0;j<k;j++)Z(L/2-9+r.below(18));if(r.below(2))for(int j=0;j<4;j++)Z(r.below(4));if(r.below(2))for(int j=0;j<4;j++)Z(L-1-r.below(4));if(mode==2){int side=r.below(2);for(int j=0;j<L/2;j++)if(r.below(3)==0)Z(side?L-1-j:j);}if(r.below(3)==0)Z(0);if(r.below(3)==0)Z(L-1);}else for(int j=0;j<L;j++)if(r.below(3)==0)Z(j);
      int tz=0,m=0;for(int j=0;j<L;j++)if(!w.at(j)){bool in=j>0&&j<L-1;int nm=in?max(0,m+(((j+1)&1)==ep?-1:1)):m;if(tz==2||nm>1){w.b|=1ull<<j;tz=0;}else{tz++;m=nm;}}else tz=0;
      if(!okep(w,ep))continue;wd++;one(w,ep,S,bg);}
    #pragma omp critical
    {words+=wd;bigg+=bg;for(auto&x:S)for(int i=0;i<2;i++)stat_[x.first][i]+=x.second[i];}}}
 long t=0,f=0;for(auto&x:stat_){if(c>4||(string(a[1])=="all"&&c>3))printf("  %-28s %12ld  not usable %ld\n",x.first.c_str(),x.second[0],x.second[1]);t+=x.second[0];f+=x.second[1];}printf("%s %s: words (with naming) %ld, pairs %ld, branches seen %zu, named cut not usable %ld, |g|>8 %ld\n",a[1],a[2],words,t,stat_.size(),f,bigg);}
