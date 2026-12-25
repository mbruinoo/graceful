// The eight layouts, conditions derived by me from the joining rule. A solution carries every place needed to build the labelling.
#pragma once
#include "base.h"
struct Word{ string w; int L; vector<array<int,2>> pre; Word(const string&s):w(s),L(s.size()),pre(L+1){ pre[0]={0,0}; for(int i=0;i<L;i++){ pre[i+1]=pre[i]; pre[i+1][i&1]++; if(w[i]=='1') pre[i+1][!(i&1)]++; } }
  int c(int i,int j,int s)const{ return pre[j][s]-pre[i][s]; } int n(int i,int j)const{ return c(i,j,0)+c(i,j,1); } };
// surplus <= 1 in every stretch of inner steps (words of Theorem U)
static bool inU(const string&w){ int L=w.size(); for(int nm=0;nm<2;nm++){ int best=0,cur=0; for(int i=1;i<L-1;i++){ int x=w[i]=='1'?0:((i&1)==nm?1:-1); cur=max(0,cur+x); best=max(best,cur); } if(best<=1) return true; } return false; }
struct Sol{ const char*name=nullptr; bool mir=false; int k=0; int cut[7]; int h[6]; /*height rank of piece*/ int f[6],l[6]; /*places of first,last step inside each piece, -1 = free*/ int bi=0,c=0; };
struct Lays{ const Word&W; int v,lf,t,R; Blocks&B; int BN; int MIN=1; bool useT=true,empt=false;
  int xz=-9; // cache of X shape
  Lays(const Word&W,int v,int lf,int t,Blocks&B,int BN):W(W),v(v),lf(lf),t(t),R((v&1)^lf),B(B),BN(BN){}
  bool zoX(int i)const{ if(W.w[0]!='0') return false; for(int a=1;a<i;a++) if(W.w[a]!='1') return false; return true; }
  bool ozY(int j)const{ if(W.w[W.L-1]!='0') return false; for(int a=W.L-2;a>=j;a--) if(W.w[a]!='1') return false; return true; }
  struct EndS{ int size; int mode; u32 m; bool ok(int p)const{ if(p<0||p>=size) return false; return mode==0?true:mode==1?!(p&1):(m>>p&1); } };
  EndS X(int i)const{ EndS e; e.size=W.c(0,i,(i-1)&1); if(W.n(0,i)<=NT){ e.mode=2; e.m=TB.last(W.w.data(),i); } else e.mode=zoX(i)?1:0; return e; }
  EndS Y(int j)const{ EndS e; e.size=W.c(j,W.L,j&1); if(W.n(j,W.L)<=NT){ string r(W.w.begin()+j,W.w.end()); reverse(r.begin(),r.end()); e.mode=2; e.m=TB.last(r.data(),r.size()); } else e.mode=ozY(j)?1:0; return e; }
  struct Mid{ const char*w; int L; Two S; int n,F,G; const u32*r; bool ok(int p,int q)const{ if(p<0||q<0||p>=F||q>=G) return false; return r?(r[p]>>q&1):claimA(w,L,S,p,q); } int low()const{ return r?0:(n<=38?4:mu(n)); } };
  Mid M(int a,int b)const{ Mid m; m.w=W.w.data()+a; m.L=b-a; m.S={{W.c(a,b,a&1),W.c(a,b,!(a&1))}}; m.n=m.S.n(); m.F=m.S.s[0]; m.G=m.S.s[(m.L-1)&1]; m.r=m.n<=NT?TB.row(m.w,m.L):nullptr; return m; }
  struct Win{ int i,j; vector<array<int,3>> t; vector<int> cs; int es,fs,F,G,br; };
  vector<Win> wins; void windows(){ for(int i=v;i>=(empt?0:1);i--){ if(W.n(i,v+1)>BN) break; for(int j=v+1;j<=(empt?W.L:W.L-1)&&W.n(i,j)<=BN;j++){ if(i==0&&j==W.L) continue; Win q; q.i=i;q.j=j;q.es=i&1;q.fs=(j-1)&1; const Trip&T=B.get(W.w.substr(i,j-i),v-i,lf); q.F=T.F;q.G=T.G;q.br=T.V; set<int> cs; for(int a=0;a<T.F;a++) for(int c=0;c<T.V;c++) for(u64 m=T.at(a,c);m;m&=m-1){ q.t.push_back({a,c,__builtin_ctzll(m)}); cs.insert(c); } q.cs.assign(cs.begin(),cs.end()); if(q.t.size()) wins.push_back(q); } } }
  Sol s; bool put(const char*nm,initializer_list<int> cut,initializer_list<int> h,initializer_list<int> f,initializer_list<int> l,int bi,int c){ s.name=nm; s.k=h.size(); copy(cut.begin(),cut.end(),s.cut); copy(h.begin(),h.end(),s.h); copy(f.begin(),f.end(),s.f); copy(l.begin(),l.end(),s.l); s.bi=bi; s.c=c; return true; }
  static vector<int> cand(const Mid&m,int size){ vector<int> r; if(m.r){ for(int i=0;i<size;i++) r.push_back(i); return r; } int a=m.low(); set<int> q; for(int d:{0,1,size-2,size-1}) q.insert(d); for(int k=0;k<4;k++){ q.insert(a+k); q.insert(size-1-a-k); } for(int d:q) if(d>=0&&d<size) r.push_back(d); return r; }
  static bool ONLYI(){ static const bool x=getenv("ONLYI")!=nullptr; return x; }
  static bool LIT(){ static const bool x=getenv("LIT")!=nullptr; return x; } // LIT=1: only the conditions printed in the table of INNER3.md
  // the lowest few far-end values that a long piece can give
  template<class Fn> static bool far(const Mid&m,int from,int size,Fn f){ int a=max(from,m.low()); int hi=m.r?size:min(size,a+5); for(int d=a;d<hi;d++) if(f(d)) return true; return false; }
  bool stage(int st){ int L=W.L; for(auto&q:wins){ int i=q.i,j=q.j; EndS XS=i?X(i):EndS{1,0,0},YS=j<L?Y(j):EndS{1,0,0}; int xs[2]={W.c(0,i,0),W.c(0,i,1)},bs[2]={W.c(i,j,0),W.c(i,j,1)}; int xr=xs[R]; auto Xok=[&](int p){ return !i||XS.ok(p); }; auto Xd=[&](int d){ return !i||XS.ok(XS.size-1-d); }; auto Yok=[&](int p){ return j==L||YS.ok(p); };
      if(st==0){ if(!ONLYI()) for(auto&a:q.t){ if(a[1]==t&&Xok(q.F-1-a[0])&&Yok(q.G-1-a[2]+xs[q.fs])) return put("U",{0,i,j,L},{1,0,2},{-1,a[0],q.G-1-a[2]+xs[q.fs]},{q.F-1-a[0],a[2],-1},1,a[1]);
          if(useT&&a[1]+xr==t&&Xd(a[0])&&Yok(q.G-1-a[2])) return put("T",{0,i,j,L},{0,1,2},{-1,a[0],q.G-1-a[2]},{XS.size-1-a[0],a[2],-1},1,a[1]); }
        if(j<L&&!ONLYI()){ // S, L0, L1: M = [j,b)
          for(int c:q.cs) for(int kind=0;kind<2;kind++){ int need=kind?t-c:t-c-xr; if(need<0) continue; // number of nodes of R in M
            for(int b=lower_bound(W.pre.begin()+j,W.pre.end(),need+W.pre[j][R],[&](const array<int,2>&x,int y){return x[R]<y;})-W.pre.begin();b<L&&W.c(j,b,R)==need;b++){ if(b<=j||W.n(j,b)<MIN) continue; Mid m=M(j,b); EndS Y2=Y(b); int ls=(b-1)&1; int ms[2]={W.c(j,b,0),W.c(j,b,1)};
              for(auto&a:q.t) if(a[1]==c){ int md; 
                if(kind){ if(Xok(q.F-1-a[0])){ md=m.F-1-a[2]; if(far(m,0,m.G,[&](int d){ return m.ok(md,m.G-1-d)&&Y2.ok(d+bs[ls]+xs[ls])&&put("L0",{0,i,j,b,L},{2,1,0,3},{-1,a[0],md,d+bs[ls]+xs[ls]},{q.F-1-a[0],a[2],m.G-1-d,-1},1,c); })) return true; } }
                else { md=m.F-1-a[2]; if(Xd(a[0]+ms[q.es])&&far(m,0,m.G,[&](int d){ return m.ok(md,m.G-1-d)&&Y2.ok(d+bs[ls])&&put("S",{0,i,j,b,L},{0,2,1,3},{-1,a[0],md,d+bs[ls]},{XS.size-1-a[0]-ms[q.es],a[2],m.G-1-d,-1},1,c); })) return true;
                  md=m.F-1-a[2]-xs[q.fs]; if(md>=0&&Xd(a[0])) for(int d:cand(m,m.G)) if((!LIT()||d<2||m.r)&&m.ok(md,m.G-1-d)&&Y2.ok(d+bs[ls]+xs[ls])) return put("L1",{0,i,j,b,L},{1,2,0,3},{-1,a[0],md,d+bs[ls]+xs[ls]},{XS.size-1-a[0],a[2],m.G-1-d,-1},1,c); } } } } }
        if(i) for(int c:q.cs){ int need=t-c; if(need<=0) continue; for(int b=i-1;b>=1;b--){ int r=W.c(b,i,R); if(r>need) break; if(r<need||W.n(b,i)<MIN) continue; Mid m=M(b,i); EndS X2=X(b); int ls=b&1; int x2=W.c(0,b,q.fs); for(auto&a:q.t) if(a[1]==c&&a[0]<m.G&&Yok(q.G-1-a[2]+x2)){ int ml=m.G-1-a[0]; if(far(m,0,m.F,[&](int d){ return m.ok(m.F-1-d,ml)&&X2.ok(d+bs[ls])&&put("I",{0,b,i,j,L},{2,0,1,3},{-1,m.F-1-d,a[0],q.G-1-a[2]+x2},{d+bs[ls],ml,a[2],-1},2,c); })) return true; } } } }
      else if(st==1&&i&&j<L){ // R2: X' [b,i) B [j,d) Y'
        for(int b=i-1;b>=1;b--){ int xb=W.c(0,b,R); if(W.n(b,i)<MIN) continue; Mid m1=M(b,i); EndS X2=X(b); int zs=b&1; for(int c:q.cs){ int need=t-c-xb; if(need<=0) continue; for(int d=lower_bound(W.pre.begin()+j,W.pre.end(),need+W.pre[j][R],[&](const array<int,2>&x,int y){return x[R]<y;})-W.pre.begin();d<L&&W.c(j,d,R)==need;d++){ if(d<=j||W.n(j,d)<MIN) continue; Mid m2=M(j,d); EndS Y2=Y(d); int ls=(d-1)&1; int m2s[2]={W.c(j,d,0),W.c(j,d,1)},m1s[2]={W.c(b,i,0),W.c(b,i,1)};
              if(m1.low()+m2s[zs]+bs[zs]>=X2.size+(m1.r?99:0)||m2.low()+bs[ls]+m1s[ls]>=Y2.size) continue;
              for(auto&a:q.t) if(a[1]==c){ int md2=m2.F-1-a[2],l1=q.F-1-a[0]; if(md2<0||l1>=m1.G) continue; int f1=-1,d2=-1; far(m1,0,m1.F,[&](int e){ if(m1.ok(e,l1)){ int z=X2.size-1-(e+m2s[!((b-1)&1)]+bs[!((b-1)&1)]); if(z>=0&&X2.ok(z)){ f1=e; return true; } } return false; }); if(f1<0) continue; far(m2,0,m2.G,[&](int e){ if(m2.ok(md2,m2.G-1-e)&&Y2.ok(e+bs[ls]+m1s[ls])){ d2=e; return true; } return false; }); if(d2<0) continue;
                return put("R2",{0,b,i,j,d,L},{0,3,2,1,4},{-1,f1,a[0],md2,d2+bs[ls]+m1s[ls]},{X2.size-1-(f1+m2s[b&1]+bs[b&1]),l1,a[2],m2.G-1-d2,-1},2,c); } } } } }
      else if(st==2&&j<L){ for(int b=j+1;b<L-1;b++){ if(W.n(j,b)<MIN) continue; int ms[2]={W.c(j,b,0),W.c(j,b,1)}; if(xs[!R]+ms[!R]>W.c(b,L,R)+W.c(b,L,0)) break; Mid m2=M(j,b); int l2=(b-1)&1; for(int c:q.cs) for(int kind=0;kind<2;kind++){ int need=t-c-xr-(kind?ms[R]:0); if(need<=0) continue; for(int d=lower_bound(W.pre.begin()+b,W.pre.end(),need+W.pre[b][R],[&](const array<int,2>&x,int y){return x[R]<y;})-W.pre.begin();d<L&&W.c(b,d,R)==need;d++){ if(d<=b||W.n(b,d)<MIN) continue; int l3=(d-1)&1; int add=xs[l3]+bs[l3]+ms[l3]; EndS Y2=Y(d); if(add>=Y2.size) continue; Mid m3=M(b,d);
              for(auto&a:q.t) if(a[1]==c&&Xd(a[0])){ 
                if(kind==0){ int f2=q.G-1-a[2]; if(f2>=m2.F) continue; int base=xs[l2]+bs[l2]; if(far(m2,m3.low()-base,m2.G,[&](int e){ int D=e+base; if(!m2.ok(f2,e)||D>=m3.F) return false; for(int g:cand(m3,m3.G)) if((!LIT()||g<2||m3.r)&&m3.ok(m3.F-1-D,m3.G-1-g)&&Y2.ok(g+add)) return put("L2",{0,i,j,b,d,L},{1,2,3,0,4},{-1,a[0],f2,m3.F-1-D,g+add},{XS.size-1-a[0],a[2],e,m3.G-1-g,-1},1,c); return false; })) return true; }
                else { int f2=m2.F-1-a[2]-xs[q.fs]; if(f2<0) continue; for(int e:cand(m2,m2.G)) if((!LIT()||e>=m2.G-2||m2.r)&&m2.ok(f2,e)&&e<m3.F) for(int g:cand(m3,m3.G)) if((!LIT()||g<2||m3.r)&&m3.ok(m3.F-1-e,m3.G-1-g)&&Y2.ok(g+add)) return put("L4",{0,i,j,b,d,L},{2,3,1,0,4},{-1,a[0],f2,m3.F-1-e,g+add},{XS.size-1-a[0],a[2],e,m3.G-1-g,-1},1,c); } } } } } }
    } return false; }
};
// v at step v (lf: its leaf) of w, wanted place t (t <= (R-1)/2 is the text's normal form)
static bool direct(const string&w,int v,int lf,int t,Blocks&B,int BN,Sol&out,bool empt,int stages=3){ Word A(w); string r(w.rbegin(),w.rend()); Word C(r); Lays a(A,v,lf,t,B,BN),b(C,A.L-1-v,lf,t,B,BN); a.empt=b.empt=empt; a.windows(); b.windows(); for(int s=0;s<stages;s++){ if(a.stage(s)){ out=a.s; out.mir=false; return true; } if(b.stage(s)){ out=b.s; out.mir=true; return true; } } return false; }
