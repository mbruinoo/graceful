// INNER4, the literal follower. Reads "word v lf t" (v counted from 0, lf = 1: the leaf of that step) and tries exactly the layouts of the table in section 2, with the printed conditions, and their mirror images.
// Long pieces: Theorem A'-26 (17 nodes or more, threshold 4 up to 38 nodes, floor(26n/100)-3 from 39 on) with its parity rule; a far end is asked for its threshold or one more, nothing else.
// X and Y: tables to 25 nodes, Statement N above. B: tables (complete search to 13 nodes, joins above), at most BN nodes. c = 0..CMAX (10). X empty only in L0 and U.
// follow BN < pairs      prints the pairs left (words of Theorem U2 counted apart) and how often each layout was used
#include "pieces.h"
struct Wd{ string w; int L; vector<array<int,3>> q; Wd(const string&s):w(s),L(s.size()),q(L+1){ q[0]={0,0,0}; for(int i=0;i<L;i++){ q[i+1]=q[i]; q[i+1][i&1]++; if(w[i]=='1') q[i+1][!(i&1)]++; else q[i+1][2]++; } } int c(int a,int b,int s)const{ return q[b][s]-q[a][s]; } int n(int a,int b)const{ return c(a,b,0)+c(a,b,1); } int bare(int a,int b)const{ return a<b?q[b][2]-q[a][2]:0; } };
static int th(int n){ return n<=38?4:26*n/100-3; }
// M = [a,b), first step on place pf, last step on place pl (places inside M). A'-26 grants it if one end is on place (or depth) 0 or 1, the other at least th from that extreme, and the parity rule does not exclude it.
static bool grant(const Wd&W,int a,int b,int pf,int pl){ int n=W.n(a,b),F=W.c(a,b,a&1),G=W.c(a,b,(b-1)&1); if(n<17||pf<0||pl<0||pf>=F||pl>=G) return false; int T=th(n),df=F-1-pf,dl=G-1-pl; if(!((pf<2&&pl>=T)||(pl<2&&pf>=T)||(df<2&&dl>=T)||(dl<2&&df>=T))) return false;
  int A=W.c(a,b,0),B=W.c(a,b,1),D=(A-1)*(B-1); int inner=W.bare(a+1,b-1); if(W.w[a]=='1') D+=pf; if(W.w[b-1]=='1') D+=pl; int other[2]={W.c(a,b,(a+1)&1),W.c(a,b,b&1)};
  if(W.w[a]=='0'&&W.w[a+1]=='0'&&(pf==0||df==0)){ inner--; D+=pf==0?0:other[0]-1; } if(b-2>a+1&&W.w[b-1]=='0'&&W.w[b-2]=='0'&&(pl==0||dl==0)){ inner--; D+=pl==0?0:other[1]-1; } return inner>0||!(D&1); }
// end piece: the step at the cut on place p. [0,i) for X, [j,L) for Y
static bool endok(const Wd&W,int a,int b,bool isY,int p){ int s=isY?a&1:(b-1)&1,k=W.c(a,b,s),n=W.n(a,b); if(p<0||p>=k) return false; if(n<=NP){ string x=W.w.substr(a,b-a); if(isY) reverse(x.begin(),x.end()); return TB.last(x.data(),x.size())>>p&1; } char far=isY?W.w[b-1]:W.w[a]; return !(far=='0'&&W.bare(a,b)==1&&(p&1)); }
struct Try{ const Wd&W; int v,lf,t,BN; Blocks&B; const char*how=nullptr; int V;
  bool X(int i,int p)const{ return endok(W,0,i,false,p); } bool Y(int j,int p)const{ return endok(W,j,W.L,true,p); }
  // cuts z > a (dir 1) or z < a (dir -1) with exactly r nodes of v's side between
  void cuts(int a,int r,int dir,vector<int>&o)const{ o.clear(); if(r<1) return; if(dir>0){ int lo=a,hi=W.L; while(lo<hi){ int m=(lo+hi)/2; if(W.c(a,m,V)<r) lo=m+1; else hi=m; } for(int z=lo;z<W.L&&W.c(a,z,V)==r;z++) o.push_back(z); } else { int lo=0,hi=a; while(lo<hi){ int m=(lo+hi+1)/2; if(W.c(m,a,V)<r) hi=m-1; else lo=m; } for(int z=lo;z>0&&W.c(z,a,V)==r;z--) o.push_back(z); } }
  // last long piece M=[a,b), then Y; first step on depth d; `below` = nodes on side l of the pieces above M and below Y. Y takes the depth of M's last step plus those.
  template<class F> bool lastM(int a,int b,int d,bool anyfar,F below)const{ int f=a&1,l=(b-1)&1,F1=W.c(a,b,f),G=W.c(a,b,l),n=W.n(a,b); if(n<17) return false; int T=th(n),u=below(l); int e[4]={T,T+1,0,1}; for(int k=0;k<4;k++){ int dl=e[k]; if(k<2&&d>1) continue; if(k>=2&&d<T) continue; if(grant(W,a,b,F1-1-d,G-1-dl)&&Y(b,dl+u)) return true; } if(d<=F1-1-T) for(int pl=0;pl<2;pl++) if(grant(W,a,b,F1-1-d,pl)&&Y(b,G-1-pl+u)) return true; return false; }
  bool run(){ int L=W.L; vector<int> Z,Q; for(int s=0;s<BN&&s<L;s++) for(int g=0;g<=s;g++){ int h=s-g,i=v-g,j=v+h+1; if(i<0||j>=L||W.n(i,j)>BN) continue; string b=W.w.substr(i,s+1); const Blk&T=B.get(b,g,lf); int es=i&1,fs=(j-1)&1,vb=V^(i&1); (void)vb; auto P=[&](int a,int b,int s){ return W.c(a,b,s); }; auto b_=[&](int s){ return W.c(i,j,s); }; auto x_=[&](int s){ return W.c(0,i,s); }; int xV=x_(V);
      for(int c=0;c<=CX&&c<T.V&&c<=t;c++) for(int al=0;al<T.F;al++){ u64 m=T.at(al,c); if(!m) continue; int ad=T.F-1-al; bool e0=i==0;
        for(u64 y=m;y;y&=y-1){ int be=__builtin_ctzll(y),bd=T.G-1-be; int xf=x_(fs);
          bool Xa=e0||X(i,ad);
          if(c==t&&Xa&&Y(j,bd+xf)){ how="U"; return true; }
          if(be<2&&Xa){ cuts(j,t-c,1,Z); for(int z:Z) if(lastM(j,z,be,false,[&](int l){ return b_(l)+x_(l); })){ how="L0"; return true; } // L0 and L6 share X and B
            for(int q:Z) for(int z=j+2;z<q-1;z++){ int n2=W.n(j,z); if(n2<17) continue; if(W.n(z,q)<17) break; int tt=(z-1)&1,G2=P(j,z,tt),T2=th(n2); for(int D=0;D<=G2-1-T2;D++){ if(D>1&&D<th(W.n(z,q))) { D=th(W.n(z,q))-1; continue; } if(D>1&&D>th(W.n(z,q))+1&&D<G2-1-T2-1) continue; if(grant(W,j,z,P(j,z,fs^1)-1-be,D)&&lastM(z,q,D,false,[&](int l){ return b_(l)+x_(l)+P(j,z,l); })){ how="L6"; return true; } } } }
          if(!e0){ bool Xl=X(i,x_(es^1)-1-al); 
            if(be<2){ cuts(j,t-c-xV,1,Z); for(int z:Z) if(X(i,x_(es^1)-1-al-P(j,z,es))&&lastM(j,z,be,false,[&](int l){ return b_(l); })){ how="S"; return true; } }
            if(Xl){ int D=be+xf; cuts(j,t-c-xV,1,Z); for(int z:Z) if(lastM(j,z,D,false,[&](int l){ return b_(l)+x_(l); })){ how="L1"; return true; }
              for(int q:Z) for(int z=j+2;z<q-1;z++){ if(W.n(j,z)<17) continue; if(W.n(z,q)<17) break; int F2=P(j,z,fs^1),tt=(z-1)&1,G2=P(j,z,tt),T2=th(W.n(j,z)); for(int k=0;k<4;k++){ int pl=k<2?G2-1-k:k-2; if(k<2?D<T2:D>F2-1-T2) continue; if(grant(W,j,z,F2-1-D,pl)&&lastM(z,q,pl,false,[&](int l){ return b_(l)+x_(l)+P(j,z,l); })){ how="L4"; return true; } } }
              if(bd<2) for(int z=j+2;z<L-2;z++){ int n2=W.n(j,z); if(n2<17) continue; cuts(z,t-c-xV,1,Q); if(Q.empty()) break; int tt=(z-1)&1,G2=P(j,z,tt),T2=th(n2),off=x_(tt)+b_(tt); for(int q:Q){ int n3=W.n(z,q); if(n3<17) continue; int F3=P(z,q,tt^1),T3=th(n3); int lo=off+T2,hi=min(off+G2-1,F3-1); set<int> Ds; for(int D:{lo,lo+1,T3,T3+1,F3-1-T3,F3-2-T3,hi,hi-1}) if(D>=lo&&D<=hi) Ds.insert(D); for(int D:Ds) if(grant(W,j,z,bd,D-off)&&lastM(z,q,D,false,[&](int l){ return b_(l)+x_(l)+P(j,z,l); })){ how="L2"; return true; } } } }
            if(be<2){ cuts(j,t-c-xV,1,Z); for(int q:Z) for(int z=j+2;z<q-1;z++){ int n2=W.n(j,z); if(n2<17) continue; if(W.n(z,q)<17) break; if(!X(i,x_(es^1)-1-al-P(j,z,es))) break; int tt=(z-1)&1,G2=P(j,z,tt),T2=th(n2),off=x_(tt),F3=P(z,q,tt^1),T3=th(W.n(z,q)); int hi=min(off+G2-1-T2,F3-1); set<int> Ds; for(int D:{off,off+1,T3,T3+1,F3-1-T3,F3-2-T3,hi,hi-1}) if(D>=off&&D<=hi) Ds.insert(D); for(int D:Ds) if(grant(W,j,z,P(j,z,fs^1)-1-be,D-off)&&lastM(z,q,D,false,[&](int l){ return b_(l)+x_(l)+P(j,z,l); })){ how="L7"; return true; } } }
            // pieces on the left of B: M1 = [z,i), X' = [0,z)
            if(al<2){ cuts(i,t-c,-1,Z); for(int z:Z){ int n1=W.n(z,i); if(n1<17) continue; int s1=z&1,F=P(z,i,s1),T1=th(n1); for(int d=T1;d<=T1+1;d++) if(grant(W,z,i,F-1-d,P(z,i,es^1)-1-al)&&X(z,d+b_(s1))&&Y(j,bd+P(0,z,fs))){ how="I"; return true; } } }
            if(ad<2) for(int z=i-2;z>0;z--){ int n1=W.n(z,i); if(n1<17) continue; int xp=P(0,z,V),s1=z&1,T1=th(n1); int need=t-c-xp; if(need<1) continue; cuts(j,need,1,Q); if(Q.empty()) break; for(int d=T1;d<=T1+1;d++) if(grant(W,z,i,d,ad)) for(int q:Q){ if(W.n(j,q)<17) continue;
                  if(X(z,P(0,z,s1^1)-1-d-b_(s1))&&lastM(j,q,be+P(0,z,fs),false,[&](int l){ return b_(l)+P(0,z,l)+P(z,i,l); })){ how="W"; return true; }
                  if(be<2&&X(z,P(0,z,s1^1)-1-d-b_(s1)-P(j,q,s1))&&lastM(j,q,be,false,[&](int l){ return b_(l)+P(z,i,l); })){ how="R2"; return true; } } } }
        } } }
    return false; } };
static bool classU(const string&w){ for(int e=0;e<2;e++){ int s=0,m=0; for(size_t i=1;i+1<w.size();i++){ s=max(0,s+(w[i]=='1'?0:(int)(i&1)==e?1:-1)); m=max(m,s); } if(m<=2) return true; } return false; }
int main(int ac,char**av){ int BN=atoi(av[1]); double lim=ac>2?atof(av[2]):1e9; CX=getenv("CMAX")?atoi(getenv("CMAX")):10; TB.build(); smallBlocks(); struct Q{ string w; int v,lf,t; }; vector<Q> in; Q q; while(cin>>q.w>>q.v>>q.lf>>q.t) in.push_back(q); map<string,long> H; long left=0,inU=0,skip=0,N0=0,N1=0; double t0=omp_get_wtime(); int shown=0;
  #pragma omp parallel
  { Blocks B;
  #pragma omp for schedule(dynamic,4)
  for(size_t k=0;k<in.size();k++){ const Q&q=in[k]; if(omp_get_wtime()-t0>lim){
      #pragma omp atomic
      skip++;
      continue; } B.trim(); Wd W(q.w); string r(q.w.rbegin(),q.w.rend()); Wd Rv(r); Try A{W,q.v,q.lf,q.t,BN,B}; A.V=(q.v&1)^q.lf; int R=W.c(0,W.L,A.V); MUST(2*q.t<=R-1); bool ok=A.run(); string how=ok?A.how:""; if(!ok){ int v2=W.L-1-q.v; Try M{Rv,v2,q.lf,q.t,BN,B}; M.V=(v2&1)^q.lf; ok=M.run(); if(ok) how=string(M.how)+"'"; }
      #pragma omp critical
      { int n=W.n(0,W.L); N0=N0?min<long>(N0,n):n; N1=max<long>(N1,n); if(ok) H[how]++; else if(classU(q.w)) inU++; else { left++; if(shown++<10) printf("LEFT %s %d %d %d (%d nodes)\n",q.w.size()<=400?q.w.c_str():"(long)",q.v,q.lf,q.t,n); if(FILE*f=getenv("OUT")?fopen(getenv("OUT"),"a"):nullptr){ fprintf(f,"%s %d %d %d\n",q.w.c_str(),q.v,q.lf,q.t); fclose(f); } } } } }
  printf("pairs %zu, %ld to %ld nodes, LEFT %ld, in words of Theorem U2 %ld, not run %ld, %.0f s |",in.size(),N0,N1,left,inU,skip,omp_get_wtime()-t0); for(auto&p:H) printf(" %s:%ld",p.first.c_str(),p.second); puts(""); return left>0; }
