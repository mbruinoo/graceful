// Lemma 2 for surplus 2, all sizes from 65 nodes on, by a finite check that does not use the hand proof.
// Steps are counted from the balance point: steps -5..0 | 1..6 are the window, cuts -4..5. With n>=65 there are 11 steps on both sides,
// so each far part has at least 5 letters. Of a far part U1-U5 need only: first two letters, end letter, number of interior 0s other
// than v (up to 3), surplus (at most -14 counts as -14), v and whether it sits in a tight shape at the end; the class needs the largest
// surplus of a stretch starting at the window. All such states are found by adding letters outwards until nothing new comes.
// usage: win            the check       |  win test N seed   : random words, the reduced rule against U1-U5 literally
#include "lem1.h"
#include <set>
#include <map>
typedef unsigned __int128 M128;
struct Far{ int f0,f1,b,fz,s,pre,hasv,vint,tf; auto t()const{return std::make_tuple(f0,f1,b,fz,s,pre,hasv,vint,tf);} bool operator<(const Far&o)const{return t()<o.t();} };
struct Mid{ int len,f0,f1,l1,l2,l3,fz,s,pre,cur,tot,v,vb,vlast; auto t()const{return std::make_tuple(len,f0,f1,l1,l2,l3,fz,s,pre,cur,tot,v,vb,vlast);} bool operator<(const Mid&o)const{return t()<o.t();} };
static const int CAP=-14;
#ifndef LIM
#define LIM 5   // largest |R_x-R_y| allowed; with 4 the check fails
#endif
// tight at the far end, everything else leafed. l1,l2,l3 = last interior letters (l1 next to the end), b end letter, v: 1 end leaf, 2 end spine, 3 leaf of l1's step, 4 spine of l1's step
static bool tfar(int kind,int b,int l1,int l2,int l3,int fz){ int r;
  if(kind==1){ r=l1?0:(l2?1:(l3?2:3)); return r<=2&&fz==r; }
  if(kind==2){ if(b) return false; r=l1?0:(l2?1:(l3?2:3)); return r>=1&&r<=2&&fz==r; }
  if(kind==3){ r=l2?0:(l3?1:2); return l1&&r>=1&&fz==r; }     // run at l2,l3; if a third 0 followed it would be 000
  if(kind==4) return !l1&&!l2&&fz==1; return false; }
static std::set<Far> farStates(int op,int rs,bool withv){ // rs 1: v on O. first far step is step 7
  std::set<Far> out; std::set<Mid> seen; std::vector<Mid> q; Mid z{0,1,1,1,1,1,0,0,0,0,0,0,0,0}; seen.insert(z); q.push_back(z);
  while(!q.empty()){ Mid m=q.back(); q.pop_back(); int step=7+m.len; bool O=(step&1)==op;
    if(m.len>=4) for(int b=0;b<2;b++){ if(!b&&!m.l1&&!m.l2) continue; int s=std::max(CAP,m.s+(b?0:(O?1:-1)));
        Far f{m.f0,m.f1,b,m.fz,s,m.pre,m.v,m.vb,0}; if(!withv){ out.insert(f); continue; }
        if(m.v){ f.tf=m.vlast?tfar(m.vb?4:(m.l1?3:0),b,m.l1,m.l2,m.l3,m.fz)&&(m.vlast==(m.vb?2:1)):0; out.insert(f); continue; }
        // v at the end step
        if((O?1:0)==rs){ Far h=f; h.hasv=1; h.vint=0; h.tf=tfar(2,b,m.l1,m.l2,m.l3,m.fz); out.insert(h); }
        if((O?0:1)==rs&&b){ Far h=f; h.hasv=1; h.vint=0; h.tf=tfar(1,b,m.l1,m.l2,m.l3,m.fz); out.insert(h); } }
    for(int b=0;b<2;b++){ if(!b&&!m.l1&&!m.l2&&m.len>=2) continue; Mid k=m; int d=b?0:(O?1:-1); k.s=std::max(CAP,m.s+d); k.cur=std::max(0,m.cur+d); if(k.cur>2) continue;
      // pre: largest surplus of a stretch that starts at the window; m.tot is its running value (below -3 it can never matter again)
      k.tot=std::max(CAP,m.tot+d); k.pre=std::max(m.pre,k.tot); if(k.pre>2) continue; if(m.len==0) k.f0=b; if(m.len==1) k.f1=b; k.l3=m.l2;k.l2=m.l1;k.l1=b; k.len=m.len+1; if(k.len>=8) k.len-=2; k.vlast=0;
      auto push=[&](Mid x){ if(seen.insert(x).second) q.push_back(x); };
      { Mid x=k; if(!b) x.fz=std::min(3,x.fz+1); push(x); }
      if(withv&&!m.v){ if((O?1:0)==rs){ Mid x=k; x.v=1; x.vb=!b; x.vlast=2; push(x); } if((O?0:1)==rs&&b){ Mid x=k; x.v=1; x.vb=0; x.vlast=1; push(x); } } } }
  return out; }
struct W12{ int w[12]; int op,rs,v; }; // letters of steps -5..6; op parity of O-steps; v: 0 far right, 1 not on the right at all, else 2*(step+5)+leaf+2
static inline int at(const W12&W,int j){ return W.w[j+5]; }
// left cuts, v to the right. g[c+6]=R_x-R_y at cut c. Fills masks for the left and right far states
struct Cond{ bool on; bool sx; int base; bool leafu; int wzx,wzy; int c; bool g2; int near; int nearz; bool vint; bool z0,zz; };
static int prep(const W12&W,const int*g,int cmax,int cmin,Cond*C){ int n=0; int vs=99,vl=0; if(W.v>=2){ vs=(W.v-2)/2-5; vl=(W.v-2)&1; } if(W.v==1) return 0; int lim=LIM;
  for(int c=cmin;c<=cmax;c++){ if(W.v>=2&&vs<c+2) continue; if(W.v==0&&c>4) continue; int G=g[c+6]; if(G>0||G<-lim) continue; Cond q; q.c=c; bool cO=((c&1)==W.op); q.sx=(W.rs==1)!=cO; // O-step & v on E: x; E-step & v on O: x
    // v on E: E-step +y, O-step -x ; v on O: E-step +x, O-step -y
    q.on=true; int ws=0; for(int j=-5;j<=6;j++) if(!at(W,j)&&((j<=c)==q.sx)) ws+=((j&1)==W.op)?1:-1; q.base=cO?(-G-ws):(-G+ws); q.g2=G<=-2; q.leafu=at(W,c+1); q.wzx=q.wzy=0; for(int j=-5;j<c;j++) q.wzx+=!at(W,j);
    for(int j=c+2;j<=6;j++) if(!at(W,j)&&!(W.v>=2&&j==vs&&!vl)) q.wzy++; q.vint=W.v>=2&&!vl&&!at(W,vs); q.near=0; if(W.v>=2&&vs==c+2){ if(vl) q.near=3; else if(!at(W,vs)) q.near=4; } q.z0=!at(W,c); q.zz=q.z0&&(c-1>=-5?!at(W,c-1):false); q.nearz=c; C[n++]=q; }
  return n; }
static M128 maskL(const W12&W,const Cond*C,int n,const Far&l){ M128 r=0; for(int i=0;i<n;i++){ const Cond&q=C[i]; bool cO=((q.c&1)==W.op); int m=0; bool m5=true,m6=true; if(q.sx){ if(cO&&l.s<=CAP+3) m5=m6=false; else { m=q.base+(cO?-l.s:l.s); m5=m<=5; m6=m<=6; } }
    bool xf=l.fz+q.wzx>0; bool zz=q.zz||(q.z0&&q.c==-5&&!l.f0); bool k1=l.b&&q.z0&&(!xf||(zz&&l.fz+q.wzx==1)); if(k1) continue; int b=0; if(m5) b|=1|4; if(m5&&xf) b|=2; if(m6&&xf) b|=8; r|=(M128)b<<(4*i); } return r; }
static M128 maskR(const W12&W,const Cond*C,int n,const Far&f){ M128 r=0; int vs=W.v>=2?(W.v-2)/2-5:99; for(int i=0;i<n;i++){ const Cond&q=C[i]; bool cO=((q.c&1)==W.op); int m=0; bool m5=true,m6=true; if(!q.sx){ if(cO&&f.s<=CAP+3) m5=m6=false; else { m=q.base+(cO?-f.s:f.s); m5=m<=5; m6=m<=6; } }
    int zy=f.fz+q.wzy; bool yf=zy>0; bool vint=q.vint||(f.hasv&&f.vint); auto let=[&](int j){ return j<=6?at(W,j):(j==7?f.f0:f.f1); };
    bool tn=false,tr=false; if(q.near==3){ int run=0; while(run<3&&vs+1+run<=8&&!let(vs+1+run)) run++; tn=run>=1&&run<=2&&zy==run; } if(q.near==4) tn=!let(vs+1)&&zy==1; if(f.hasv&&f.tf&&q.wzy==0) tr=true;
    bool u4=q.leafu||yf||(!f.b&&!vint); int b=0; if(m5&&u4&&!tn&&!tr) b|=1; if(m5&&q.leafu) b|=2; if(m5&&q.leafu&&!tn&&q.g2) b|=4; if(m6&&yf&&!tn&&!tr) b|=8; r|=(M128)b<<(4*i); } return r; }
static W12 mir(const W12&W,int vnew){ W12 X; for(int j=0;j<12;j++) X.w[j]=W.w[11-j]; X.op=1-W.op; X.rs=W.rs; X.v=vnew; return X; }
static bool Rn(const W12&W,int j){ bool O=(j&1)==W.op; return (O==(W.rs==1))||at(W,j); }
static void gs(const W12&W,int s0,int*g){ g[0+6]=-s0; for(int c=1;c<=6;c++) g[c+6]=g[c+5]+2*Rn(W,c); for(int c=-1;c>=-6;c--) g[c+6]=g[c+7]-2*Rn(W,c+1); }
struct Setup{ Cond CL[12],CR[12]; int nl,nr; W12 A,B; };
// place: 0 v far right, 1 v far left, >=2 in window
static void setup(const W12&W0,int place,int s0,Setup&S){ W12 W=W0; int g[13],h[13]; W.v=place==1?1:place; gs(W,s0,g); for(int c=-6;c<=6;c++) h[c+6]=-g[-c+6]; S.A=W; S.nl=prep(W,g,5,-4,S.CL); int vn=place==0?1:(place==1?0:2*(11-(place-2)/2)+((place-2)&1)+2); S.B=mir(W,vn); S.nr=prep(S.B,h,4,-5,S.CR); }
static M128 leftMask(const Setup&S,const Far&l){ return maskL(S.A,S.CL,S.nl,l)|(maskR(S.B,S.CR,S.nr,l)<<48); }
static M128 rightMask(const Setup&S,const Far&r){ return maskR(S.A,S.CL,S.nl,r)|(maskL(S.B,S.CR,S.nr,r)<<48); }
static Far farOf(const Vec&a,int v,int op){ // a = letters from step 7 outwards, v node index in a or -1
  Far f; int m=a.size(); f.f0=a[0]; f.f1=a[1]; f.b=a[m-1]; f.fz=0; int s=0,t=0; f.pre=0; for(int i=0;i<m;i++){ int d=a[i]?0:(((7+i)&1)==op?1:-1); s+=d; if(i<m-1){ t+=d; f.pre=std::max(f.pre,t); if(!a[i]&&v!=2*i) f.fz++; } } f.s=std::max(CAP,s); f.fz=std::min(3,f.fz); f.hasv=v>=0; f.vint=0; f.tf=0;
  if(v>=0){ int st=v>>1; if(st<m-1&&!(v&1)&&!a[st]) f.vint=1; int k=st==m-1?((v&1)?1:2):(st==m-2?((v&1)?3:(a[st]?0:4)):0); f.tf=tfar(k,a[m-1],a[m-2],a[m-3],a[m-4],f.fz); } return f; }
int main(int c,char**v){ std::set<Far> FS[2][2][2]; for(int o=0;o<2;o++) for(int r=0;r<2;r++) for(int h=0;h<2;h++) FS[o][r][h]=farStates(o,r,h);
  if(c>1){ long N=atol(v[2]); std::mt19937_64 R(atoll(v[3])); long cmp=0,diff=0,out=0,none=0;
    for(long it=0;it<N;it++){ int op=R()&1,q=1+R()%10,q2=1+R()%10,L=36+R()%50; Vec a; int cur=0; for(int l=1;l<=L;l++){ bool O=(l&1)==op; int b=(int)(R()%10)<(O?q:q2)?0:1; int z=a.size(); if(!b&&z>=2&&!a[z-1]&&!a[z-2]) b=1; if(!b&&l>1&&l<L){ int nx=std::max(0,cur+(O?1:-1)); if(nx>2) b=1; else cur=nx; } a.push_back(b); }
      Word w(a); if(w.n<65) continue; Vec ra(a.rbegin(),a.rend()); for(int x=0;x<2*L;x++) if(isNode(w,x)){ int rs=((((x>>1)+1)&1)==op)!=((x&1)==1); auto rn=[&](int k){ return ((((k&1)==op)==(rs==1))||a[k-1])?1:0; }; int g=0,c0=0; for(int k=1;k<=L;k++) g-=rn(k); while(g+2*rn(c0+1)<=0){ c0++; g+=2*rn(c0); } int s0=-g; REQ(c0>=11&&L-c0>=11&&s0<=1);
          W12 W; for(int j=0;j<12;j++) W.w[j]=a[c0-6+j]; W.op=((op-c0)%2+2)%2; W.rs=rs; int rel=(x>>1)+1-c0; int place=rel>6?0:(rel<-5?1:2*(rel+5)+(x&1)+2); Vec fr(a.begin()+c0+6,a.end()),fl(ra.begin()+(L-(c0-6)),ra.end()); 
          Far r=farOf(fr,place==0?x-2*(c0+6):-1,W.op),l=farOf(fl,place==1?2*(c0-6-1-(x>>1))+(x&1):-1,1-W.op); if(!FS[W.op][rs][place==0].count(r)||!FS[1-W.op][rs][place==1].count(l)) out++;
          Setup S; setup(W,place,s0,S); bool pred=(leftMask(S,l)&rightMask(S,r))!=0; bool lit=false; int lim=LIM; for(int d=-4;d<=5&&!lit;d++){ if(place==0&&d>4) continue; int gg=g; if(d>0) for(int k=1;k<=d;k++) gg+=2*rn(c0+k); else for(int k=0;k>d;k--) gg-=2*rn(c0+k); if(abs(gg)>lim) continue; lit=cutUsable(a,ra,x,c0+d); }
          cmp++; if(pred!=lit){ if(diff++<5) printf("DIFF %s x=%d c0=%d pred %d lit %d\n",w.str().c_str(),x,c0,pred,lit); } if(!lit) none++; } }
    printf("random words %ld: pairs compared %ld, reduced rule differs from the literal one %ld, states not in the list %ld, pairs without a cut %ld\n",N,cmp,diff,out,none); return 0; }
  printf("far states:"); for(int o=0;o<2;o++) for(int r=0;r<2;r++) printf(" op%d rs%d: %zu without v, %zu with v;",o,r,FS[o][r][0].size(),FS[o][r][1].size()); puts("");
  long wins=0,pairs=0,open=0; std::set<int> used;
  #pragma omp parallel for schedule(dynamic,8) reduction(+:wins,pairs,open)
  for(int bits=0;bits<4096;bits++) for(int op=0;op<2;op++){ W12 W; for(int j=0;j<12;j++) W.w[j]=bits>>j&1; W.op=op; bool ok=true; for(int j=0;j<10;j++) if(!W.w[j]&&!W.w[j+1]&&!W.w[j+2]) ok=false; int cur=0,mp=0,tot=0; for(int j=0;j<12;j++){ int d=W.w[j]?0:((((j-5)&1)==op)?1:-1); cur=std::max(0,cur+d); if(cur>2) ok=false; tot+=d; mp=std::max(mp,tot); } if(!ok) continue; wins++; int ms=cur;
    for(int rs=0;rs<2;rs++) for(int s0=0;s0<2;s0++){ W.rs=rs; if(!Rn(W,1)) continue; for(int place=0;place<26;place++){ if(place>=2){ int st=(place-2)/2-5,lf=(place-2)&1; if(lf&&!at(W,st)) continue; bool O=(st&1)==op; if((O!=(lf==1))!=(rs==1)) continue; }
        Setup S; setup(W,place,s0,S); std::map<std::pair<u64,std::pair<u64,int>>,int> A,B; 
        for(auto&l:FS[1-op][rs][place==1]){ if(!l.hasv&&place==1) continue; if(!l.f0&&!l.f1&&!W.w[0]) continue; if(!l.f0&&!W.w[0]&&!W.w[1]) continue; if(l.pre+mp>2) continue; M128 m=leftMask(S,l); A[{(u64)m,{(u64)(m>>64),l.pre}}]++; }
        for(auto&r:FS[op][rs][place==0]){ if(!r.hasv&&place==0) continue; if(!r.f0&&!r.f1&&!W.w[11]) continue; if(!r.f0&&!W.w[11]&&!W.w[10]) continue; if(r.pre+ms>2) continue; M128 m=rightMask(S,r); B[{(u64)m,{(u64)(m>>64),r.pre}}]++; }
        for(auto&x:A) for(auto&y:B){ if(x.first.second.second+tot+y.first.second.second>2) continue; pairs+=(long)x.second*y.second; if(!(x.first.first&y.first.first)&&!(x.first.second.first&y.first.second.first)){ open+=(long)x.second*y.second;
            #pragma omp critical
            if(used.size()<10){ used.insert(bits*100+place); printf("NO CUT window "); for(int j=0;j<12;j++) printf("%d%s",W.w[j],j==5?"|":""); printf(" op %d rs %d place %d s0 %d\n",op,rs,place,s0); } } } } } }
  printf("windows %ld, states (window, two far parts, v, balance) %ld, without a cut %ld\n",wins,pairs,open); }
