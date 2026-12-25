// Referee A on INNER4: the ROUTE of the proof, followed literally. Pieces, joints and size conditions exact; B only a window that Lemma 1 promises for the use of that layout (inside the box), c = 7..10; for L0 any window in its box.
// follow_route SECONDS < "word v lf t"   (t <= (R-1)/2). Both directions of the word. No other end choices than the printed ones.
#define main lemma1_main
#include "lemma1A.cpp"
#undef main
struct Wd{ string w; int L; vector<array<int,3>> q; Wd(const string&s):w(s),L(s.size()),q(L+1){ q[0]={0,0,0}; for(int i=0;i<L;i++){ q[i+1]=q[i]; q[i+1][i&1]++; if(w[i]=='1') q[i+1][!(i&1)]++; else q[i+1][2]++; } } int c(int a,int b,int s)const{ return q[b][s]-q[a][s]; } int n(int a,int b)const{ return c(a,b,0)+c(a,b,1);} int bare(int a,int b)const{ return a<b?q[b][2]-q[a][2]:0; } };
static int th(int n){ return n<=38?4:26*n/100-3; }
static bool par(const Wd&W,int a,int b,int pf,int pl){ int F=W.c(a,b,a&1),G=W.c(a,b,(b-1)&1),A=W.c(a,b,0),B=W.c(a,b,1),in=W.bare(a+1,b-1),D=(A-1)*(B-1); if(W.w[a]=='1') D+=pf; if(W.w[b-1]=='1') D+=pl; bool l2=false; if(W.w[a]=='0'&&W.w[a+1]=='0'&&(pf==0||pf==F-1)){ in--; l2=true; D+=pf?W.c(a,b,(a+1)&1)-1:0; } if(W.w[b-1]=='0'&&W.w[b-2]=='0'&&(pl==0||pl==G-1)&&!(l2&&b-2==a+1)){ in--; D+=pl?W.c(a,b,b&1)-1:0; } return in>0||!(D&1); }
static bool grant(const Wd&W,int a,int b,int pf,int pl){ int n=W.n(a,b); if(n<27) return false; int F=W.c(a,b,a&1),G=W.c(a,b,(b-1)&1),T=th(n); if(pf<0||pl<0||pf>=F||pl>=G) return false; int df=F-1-pf,dl=G-1-pl; return ((pf<2&&pl>=T)||(pl<2&&pf>=T)||(df<2&&dl>=T)||(dl<2&&df>=T))&&par(W,a,b,pf,pl); }
struct Run{ const Wd&W; int v,lf,t; Fast&F; const char*how=nullptr; int V;
 bool X(int i,int p)const{ int k=W.c(0,i,(i-1)&1); if(p<0||p>=k) return false; if(W.n(0,i)<18) return i<=20&&W.n(0,i)<=NT&&(TB.last(W.w.data(),i)>>p&1); return !(W.w[0]=='0'&&W.bare(0,i)==1&&(p&1)); }
 bool Y(int j,int p)const{ int k=W.c(j,W.L,j&1); if(p<0||p>=k||W.n(j,W.L)<18) return false; return !(W.w[W.L-1]=='0'&&W.bare(j,W.L)==1&&(p&1)); }
 int right(int a,int r)const{ int lo=a,hi=W.L; while(lo<hi){ int m=(lo+hi)/2; if(W.c(a,m,V)<r) lo=m+1; else hi=m; } return lo; }
 vector<int> cutsR(int a,int r)const{ vector<int> o; if(r<1) return o; for(int z=right(a,r);z<W.L&&W.c(a,z,V)==r;z++) o.push_back(z); return o; }
 vector<int> cutsL(int a,int r)const{ vector<int> o; if(r<1||W.c(0,a,V)<=r) return o; int lo=0,hi=a; while(lo<hi){ int m=(lo+hi+1)/2; if(W.c(m,a,V)<r) hi=m-1; else lo=m; } for(int z=lo;z>0&&W.c(z,a,V)==r;z--) o.push_back(z); return o; }
 template<class U> bool tail(int a,int b,int D,U up)const{ if(W.n(a,b)<27) return false; int f=a&1,l=(b-1)&1,Fs=W.c(a,b,f),G=W.c(a,b,l),T=th(W.n(a,b)),u=up(l),pf=Fs-1-D; if(D<0||pf<0) return false;
   if(D<2) for(int d=T;d<=T+1;d++) if(d<=G-2&&grant(W,a,b,pf,G-1-d)&&Y(b,d+u)) return true;
   if(D>=T&&D<=Fs-2) for(int d=0;d<2;d++) if(grant(W,a,b,pf,G-1-d)&&Y(b,d+u)) return true;
   if(D>=1&&D<=Fs-1-T) for(int p=0;p<2;p++) if(grant(W,a,b,pf,p)&&Y(b,G-1-p+u)) return true; return false; }
 bool run(){ int L=W.L; vector<int> grid; { int z=v; while(z<L){ grid.push_back(z); grid.push_back(z+1); z+=max(2,L/250); } } vector<int> gl; { int z=v-2; while(z>1){ gl.push_back(z); gl.push_back(z-1); z-=max(2,L/250); } }
  struct Win{int i,j,g;int use;}; vector<Win> Ws; const char*UN="ABDEFLe"; int box[7][4]={{14,14,19,23},{14,14,19,23},{13,13,15,23},{17,17,19,29},{16,16,20,28},{11,18,15,21},{17,17,19,29}}; string wr(W.w);
  for(int u=0;u<7;u++) for(int s=2;s<=box[u][0]+box[u][1];s++) for(int g=max(0,s-box[u][1]);g<=min(box[u][0],s);g++){ int i=v-g,j=v+s-g+1; if(i<0||j>=L-1) continue; if(u!=5&&i<1) continue; if(W.c(i,j,V)>box[u][2]||W.c(i,j,!V)>box[u][3]) continue; string b=W.w.substr(i,s+1);
    if(u!=5){ if(v<18||L-1-v<18) continue; string l=W.w.substr(v-18,i-(v-18)),r=W.w.substr(j,v+19-j); reverse(l.begin(),l.end()); if(!out(l)||!out(r)) continue; if(u==6){ string rb(b.rbegin(),b.rend()); if(!good('E',F.get(rb,s-g,lf),rb,s-g,lf)) continue; } else if(!good(UN[u],F.get(b,g,lf),b,g,lf)) continue; } Ws.push_back({i,j,g,u}); }
  for(auto&w:Ws){ int i=w.i,j=w.j,u=w.use; string b=W.w.substr(i,j-i); const TT&T=F.get(b,w.g,lf); int e=i&1,f=(j-1)&1; auto bn=[&](int s){return W.c(i,j,s);}; auto xn=[&](int s){return W.c(0,i,s);};
   for(int c=7;c<=10&&c<=t;c++) for(int a=0;a<T.F;a++) for(u64 m=T.m[a][c];m;m&=m-1){ int q=__builtin_ctzll(m),ad=T.F-1-a,bd=T.G-1-q; if((u==0&&a>1)||((u==1||u==4||u==5)&&q>1)||(u==3&&bd>1)||((u==4||u==6)&&ad>1)) continue; int xe=xn(!e);
     if(u==5){ if(i==0||X(i,ad)) for(int z:cutsR(j,t-c)) if(tail(j,z,q,[&](int l){return bn(l)+xn(l);})){ how="L0"; return true; } continue; }
     if(u==0){ for(int z:cutsL(i,t-c)) if(z>0){ int s1=z&1,F1=W.c(z,i,s1),G=W.c(z,i,!e),T1=th(W.n(z,i)); for(int d=T1;d<=T1+1;d++) if(d<=F1-2&&grant(W,z,i,F1-1-d,G-1-a)&&X(z,d+bn(s1))&&Y(j,bd+W.c(0,z,f))){ how="I"; return true; } } continue; }
     if(u==1){ for(int z:cutsR(j,t-c-xn(V))) if(X(i,xe-1-a-W.c(j,z,e))&&tail(j,z,q,[&](int l){return bn(l);})){ how="S"; return true; }
       if(X(i,ad)) for(int qq:cutsR(j,t-c)) for(int z:grid){ if(z<=j||W.n(j,z)<27||z>=qq||W.n(z,qq)<27) continue; int s=(z-1)&1,G=W.c(j,z,s),T2=th(W.n(j,z)),T3=th(W.n(z,qq)); for(int D:{0,1,T3,T3+1}) if(D<=G-1-T2&&grant(W,j,z,W.c(j,z,!f)-1-q,D)&&tail(z,qq,D,[&](int l){return bn(l)+xn(l)+W.c(j,z,l);})){ how="L6"; return true; } }
       for(int qq:cutsR(j,t-c-xn(V))) for(int z:grid){ if(z<=j||W.n(j,z)<27||z>=qq||W.n(z,qq)<27) continue; if(!X(i,xe-1-a-W.c(j,z,e))) continue; int s=(z-1)&1,G=W.c(j,z,s),T2=th(W.n(j,z)),T3=th(W.n(z,qq)),F3=W.c(z,qq,!s),off=xn(s); set<int> Ds; for(int D:{off,off+1,off+2,T3,T3+1,F3-1-T3,F3-2-T3}) if(D>=off&&D<=off+G-1-T2) Ds.insert(D); for(int D:Ds) if(grant(W,j,z,W.c(j,z,!f)-1-q,D-off)&&tail(z,qq,D,[&](int l){return bn(l)+xn(l)+W.c(j,z,l);})){ how="L7"; return true; } } continue; }
     if(u==2){ if(!X(i,xe-1-a)) continue; int D=q+xn(f); auto Z=cutsR(j,t-c-xn(V)); for(int z:Z) if(tail(j,z,D,[&](int l){return bn(l)+xn(l);})){ how="L1"; return true; }
       for(int qq:Z) for(int z:grid){ if(z<=j||W.n(j,z)<27||z>=qq||W.n(z,qq)<27) continue; int s=(z-1)&1,G=W.c(j,z,s),F2=W.c(j,z,!f),T2=th(W.n(j,z)); for(int k=0;k<4;k++){ int pl=k<2?G-1-k:k-2; if(k<2?(D<T2||D>F2-2):(D<1||D>F2-1-T2)) continue; if(grant(W,j,z,F2-1-D,pl)&&tail(z,qq,pl,[&](int l){return bn(l)+xn(l)+W.c(j,z,l);})){ how="L4"; return true; } } } continue; }
     if(u==3){ if(!X(i,xe-1-a)) continue; for(int z:grid){ if(z<=j||z>=L||W.n(j,z)<27) continue; int s=(z-1)&1,G=W.c(j,z,s),T2=th(W.n(j,z)),off=xn(s)+bn(s); for(int qq:cutsR(z,t-c-xn(V))){ if(W.n(z,qq)<27) continue; int T3=th(W.n(z,qq)),F3=W.c(z,qq,!s); set<int> Ds; for(int D:{off+T2,off+T2+1,T3,T3+1,F3-1-T3,F3-2-T3}) if(D>=off+T2&&D<=off+G-2) Ds.insert(D); for(int D:Ds) if(grant(W,j,z,bd,D-off)&&tail(z,qq,D,[&](int l){return bn(l)+xn(l)+W.c(j,z,l);})){ how="L2"; return true; } } } continue; }
     for(int z:gl){ if(z>=i||z<1||W.n(z,i)<27||W.n(0,z)<18) continue; int s=z&1,F1=W.c(z,i,s),T1=th(W.n(z,i)); int need=t-c-W.c(0,z,V); if(need<1) continue; for(int d=T1;d<=T1+1;d++) if(d<=F1-2&&grant(W,z,i,d,ad)) for(int qq:cutsR(j,need)){
         if(u==6&&X(z,W.c(0,z,!s)-1-d-bn(s))&&tail(j,qq,q+W.c(0,z,f),[&](int l){return bn(l)+W.c(0,i,l);})){ how="W"; return true; }
         if(u==4&&X(z,W.c(0,z,!s)-1-d-bn(s)-W.c(j,qq,s))&&tail(j,qq,q,[&](int l){return bn(l)+W.c(z,i,l);})){ how="R2"; return true; } } }
   } }
  return false; } };
static bool classU(const string&w){ for(int e=0;e<2;e++){ int s=0,m=0; for(size_t i=1;i+1<w.size();i++){ if(w[i]=='1') continue; s=max(0,s+((int)(i&1)==e?1:-1)); m=max(m,s); } if(m<=2) return true; } return false; }
int main(int ac,char**av){ double lim=atof(av[1]); TB.build(); completeBlocks(13); struct Qq{string w;int v,lf,t;}; vector<Qq> in; Qq q; while(cin>>q.w>>q.v>>q.lf>>q.t) in.push_back(q); map<string,long> H; long left=0,inU=0,skip=0; int n0=1<<30,n1=0; double t0=omp_get_wtime();
 #pragma omp parallel
 { Fast F;
 #pragma omp for schedule(dynamic,1)
 for(size_t k=0;k<in.size();k++){ if(omp_get_wtime()-t0>lim){
   #pragma omp atomic
   skip++;
   continue; } if(F.used>8000000){F.mem.clear();F.used=0;} const Qq&x=in[k]; Wd A(x.w); string r(x.w.rbegin(),x.w.rend()); Wd Bw(r); string how; Run a{A,x.v,x.lf,x.t,F}; a.V=(x.v&1)^x.lf; CHECK(2*x.t<=A.c(0,A.L,a.V)-1); if(a.run()) how=a.how; else { int v2=A.L-1-x.v; Run b{Bw,v2,x.lf,x.t,F}; b.V=(v2&1)^x.lf; if(b.run()) how=string(b.how)+"'"; }
  #pragma omp critical
  { n0=min(n0,A.n(0,A.L)); n1=max(n1,A.n(0,A.L)); if(how.size()) H[how]++; else if(classU(x.w)) inU++; else { left++; if(left<=15) printf("LEFT %d nodes v %d lf %d t %d of %d  %s\n",A.n(0,A.L),x.v,x.lf,x.t,A.c(0,A.L,a.V),A.L<300?x.w.c_str():"(long)"); if(getenv("OUT")){ ofstream f(getenv("OUT"),ios::app); f<<x.w<<" "<<x.v<<" "<<x.lf<<" "<<x.t<<"\n"; } } } } }
 printf("pairs %zu, %d to %d nodes, LEFT %ld, Theorem U2 words %ld, not run %ld, %.0f s |",in.size(),n0,n1,left,inU,skip,omp_get_wtime()-t0); for(auto&p:H) printf(" %s:%ld",p.first.c_str(),p.second); puts(""); }
