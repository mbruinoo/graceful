// Conjecture H from Statement A' (Proved), Statement N (Conjecture) and exact small tables: which places of every SPINE node do the cuts of INNER2.md give? Parity rule built in, no labelling built (inner_build.cpp builds).
// inner_top TABLES show MID BN < words. MID 1: M by A'; 2: two pieces; 3: M closed under joins. BN: most nodes of the exact piece B round v (0 = none). FOUR=1: X-B-M-Y. HS=1: free-neighbour cut first, H assumed for fewer nodes. CK=1: test the description of the remainder (Lemma 2).
// g++ -O3 -march=native -std=c++17 -fopenmp -I ../../notes/proofs/check_aprime inner_top.cpp
#include "tab.h"
typedef bitset<128> BS; static Tables T; static int MID=2,BN=10;static bool HS=getenv("HS");static bool FOUR=getenv("FOUR");
static int muf(int n){return n<=27?4:8*n/25-3;}
struct Wd{ string s; int L; vector<array<int,2>> pre; vector<int> z;
 Wd(string a):s(a),L(a.size()),pre(L+1),z(L+1){pre[0]={0,0};z[0]=0;for(int i=0;i<L;i++){pre[i+1]=pre[i];pre[i+1][i&1]++;if(s[i]=='1')pre[i+1][!(i&1)]++;z[i+1]=z[i]+(s[i]=='0');}}
 int c(int i,int j,int side)const{return pre[j][side]-pre[i][side];} int n(int i,int j)const{return c(i,j,0)+c(i,j,1);}
 W sub(int i,int j)const{W w{j-i,0};for(int k=i;k<j;k++)if(s[k]=='1')w.b|=1ull<<(k-i);return w;}
 bool ex(int i,int j,int p,int q)const{int A=c(i,j,0),B=c(i,j,1);int F=c(i,j,i&1),G=c(i,j,(j-1)&1);int D=(A-1)*(B-1);if(s[i]=='1')D+=p;if(s[j-1]=='1')D+=q;if(z[j-1]-z[i+1]>2)return false;
  for(int k=i+1;k<j-1;k++)if(s[k]=='0'){bool kn=false;int last=c(i,j,k&1)-1;if(k==i+1&&s[i]=='0'&&(p==0||p==F-1)){kn=true;D+=p?last:0;}else if(k==j-2&&s[j-1]=='0'&&(q==0||q==G-1)){kn=true;D+=q?last:0;}if(!kn)return false;}return D&1;} };
static BS lowmask(int k){BS b;for(int i=0;i<k;i++)b[i]=1;return b;}
static BS rev(const BS&b,int k){BS r;for(int i=0;i<k;i++)if(b[i])r[k-1-i]=1;return r;}
// triples for small words: key word,v -> for p: map t -> set of q. enumerated completely.
struct Tri{ vector<array<int,3>> v; }; static map<pair<u64,int>,Tri> tri; 
static void enumB(W w){ int S[2];w.sides(S);int L=w.L;vector<int> a(L);vector<set<array<int,3>>> res(L);u64 use[2]={0,0},sm=0; int full=w.n()-1;
 function<void(int)> go=[&](int i){ if(i==L){ for(int s=0;s<L;s++)res[s].insert({a[0],a[s],a[L-1]}); return;} int sd=i&1; for(int x=0;x<S[sd];x++)if(!(use[sd]>>x&1)){int e=i?x+a[i-1]:-1; if(i&&sm>>e&1)continue; use[sd]|=1ull<<x; if(i)sm|=1ull<<e; a[i]=x; if(!w.at(i))go(i+1); else for(int y=0;y<S[!sd];y++)if(!(use[!sd]>>y&1)&&!(sm>>(x+y)&1)){use[!sd]|=1ull<<y;sm|=1ull<<(x+y);go(i+1);use[!sd]&=~(1ull<<y);sm&=~(1ull<<(x+y));} use[sd]&=~(1ull<<x); if(i)sm&=~(1ull<<e);} }; (void)full; go(0);
 for(int s=0;s<L;s++){Tri t;t.v.assign(res[s].begin(),res[s].end());
#pragma omp critical
  tri[{(1ull<<L)|w.b,s}]=t;} }
struct Solve{ const Wd&w; int L; vector<vector<BS>> S1,S2; vector<BS> Ef,El; // Ef[i*(L+1)+j]: places of FIRST step of [i,j); El: last
 int id(int i,int j)const{return i*(L+1)+j;}
 Solve(const Wd&w_):w(w_),L(w_.L){S1.resize((L+1)*(L+1));Ef.resize(S1.size());El=Ef;
  for(int i=0;i<L;i++)for(int j=i+1;j<=L;j++){int F=w.c(i,j,i&1),G=w.c(i,j,(j-1)&1),n=w.n(i,j);auto&R=S1[id(i,j)];R.assign(F,BS());BS f,l;
   if(n<=T.N){W x=w.sub(i,j);for(int p=0;p<F;p++){R[p]=BS(T.row(x)[p]);if(R[p].any())f[p]=1;l|=R[p];}}
   else{int m=muf(n);bool sm=(j-i)&1;auto put=[&](int p,int q){if(q<0||q>=G||p<0||p>=F||(sm&&p==q)||w.ex(i,j,p,q))return;R[p][q]=1;};
    for(int k=0;k<2;k++){for(int q=m;q<G;q++){put(k,q);put(F-1-k,G-1-q);}for(int p=m;p<F;p++){put(p,k);put(F-1-p,G-1-k);}}
    f=lowmask(F);l=lowmask(G);if(w.z[j]-w.z[i]==1){if(w.s[i]=='0')for(int k=1;k<G;k+=2)l[k]=0;if(w.s[j-1]=='0')for(int k=1;k<F;k+=2)f[k]=0;}}
   Ef[id(i,j)]=f;El[id(i,j)]=l;}
  S2=S1; if(MID>1)for(int len=2;len<=L;len++)for(int i=0;i+len<=L;i++){int j=i+len;if(i==0&&j==L)continue;int F=w.c(i,j,i&1),G=w.c(i,j,(j-1)&1);if(w.n(i,j)<=T.N)continue;auto&R=S2[id(i,j)];
   for(int c=i+1;c<j;c++){int zs=(c-1)&1,us=c&1;int P=w.c(i,c,zs),Q=w.c(c,j,us),Fx=w.c(i,c,i&1),Gx=w.c(i,c,(j-1)&1);auto&X=MID>2?S2[id(i,c)]:S1[id(i,c)];auto&Y=MID>2?S2[id(c,j)]:S1[id(c,j)];
    for(int p=0;p<Fx;p++){BS r;for(int d=0;d<P&&d<Q;d++)if(X[p][P-1-d])r|=Y[d];r<<=Gx;if(r.any()){R[p]|=r;R[F-1-p]|=rev(r,G);}}
    int Fy=F-Fx; for(int p=0;p<Fx;p++){BS r;for(int d=0;d<P&&d<Q;d++)if(X[p][d])r|=Y[Q-1-d];if(r.any()){R[p+Fy]|=r;R[Fx-1-p]|=rev(r,G);}}}}
 }
 // places of v=step s. centre piece [i,j) containing v given as list (p,t,q); X=[0,i), Y=[j,L); X joined first or Y joined first.
 void centre(int i,int j,int s,int p,const BS&tq,bool fixedq,int t0,BS&out)const{ // if fixedq: v on t0, q in tq ; else v = first step (t0=p), q in tq
  int r=s&1; int F=w.c(i,j,i&1),G=w.c(i,j,(j-1)&1); (void)fixedq; int Xr=w.c(0,i,r),Yr=w.c(j,L,r);
  int xo=(i-1)&1,yo=j&1; int PX=i?w.c(0,i,xo):0,QY=j<L?w.c(j,L,yo):0; int zs=(j-1)&1,us=i&1; 
  for(int ord=0;ord<2;ord++)for(int a=0;a<2;a++)for(int b=0;b<2;b++){ // a: X high?, b: Y high?
   // offsets of the centre when its partner sees it
   if(ord==0){ if(i){int zx=a?PX-1-(F-1-p):PX-1-p; /* X low: u place p = depth of z ; X high: u depth = z place */ if(a)zx=F-1-p; if(zx<0||zx>=PX||!El[id(0,i)][zx])continue;} else if(a)continue;
     int tt=t0+((i&&!a)?Xr:0); if(j==L){out[tt]=1;continue;} int Xz=i?w.c(0,i,zs):0; bool ok=false; for(int q=0;q<G&&!ok;q++)if(tq[q]){ int depth=G-1-q+((i&&a)?Xz:0), place=q+((i&&!a)?Xz:0); int u=b?depth:QY-1-place; if(u>=0&&u<QY&&Ef[id(j,L)][u])ok=true;}
     if(ok)out[tt+(b?0:Yr)]=1; }
   else { if(j==L||!i)continue; bool ok=false; for(int q=0;q<G&&!ok;q++)if(tq[q]){int u=b?G-1-q:QY-1-q; if(u>=0&&u<QY&&Ef[id(j,L)][u])ok=true;} if(!ok)continue; int Yu=w.c(j,L,us); int depth=F-1-p+(b?Yu:0),place=p+(b?0:Yu); int zx=a?depth:PX-1-place; if(zx<0||zx>=PX||!El[id(0,i)][zx])continue; out[t0+(b?0:Yr)+(a?0:Xr)]=1; } }
 }
 // one-side version used on w: v is the first step of the centre M, or in a small B, or X|M with v the last of X
 BS firstOfM(int s)const{BS out;for(int j=s+1;j<=L;j++){auto&R=S2[id(s,j)];if(s==0&&j==L){return Ef[id(0,L)];} if(j==L){BS e=Ef[id(s,L)];for(int p=0;p<(int)R.size();p++)if(e[p])centre(s,j,s,p,BS(1),true,p,out);continue;} for(int p=0;p<(int)R.size();p++)if(R[p].any())centre(s,j,s,p,R[p],true,p,out);}return out;}
 BS firstOfY(int s)const{ // v = first step of Y=[s,L), M=[i,s), X=[0,i)
  BS out;int r=s&1;int QY=w.c(s,L,r);auto&E=Ef[id(s,L)];for(int i=1;i<s;i++){auto&R=S2[id(i,s)];int G=w.c(i,s,(s-1)&1),F=w.c(i,s,i&1);int PX=w.c(0,i,(i-1)&1),Xr=w.c(0,i,r),Mr=w.c(i,s,r);int us=i&1;int Yu=w.c(s,L,us);
   for(int b=0;b<2;b++)for(int a=0;a<2;a++){ // Y high b, then X high a
     for(int p=0;p<F;p++){int depth=F-1-p+(b?Yu:0),place=p+(b?0:Yu);int zx=a?depth:PX-1-place;if(zx<0||zx>=PX||!El[id(0,i)][zx])continue; BS q=R[p];if(q.none())continue; for(int k=0;k<G;k++)if(q[k]){int y=b?G-1-k:QY-1-k; if(y<0||y>=QY||!E[y])continue; out[y+(b?Mr:0)+(a?0:Xr)]=1;}}}}
  return out;}
 // one cut, v in the right piece y=[c,L), y by Conjecture H for fewer nodes (u uncontrolled), x by Statement N (18 nodes or more, all places of z)
 BS hstep(int s)const{BS out;int r=s&1;for(int c=1;c<=s;c++){if(w.n(0,c)<18||w.n(c,L)<16)continue;int P=w.c(0,c,(c-1)&1),Q=w.c(c,L,c&1);if(Q>P)continue;if(w.s[0]=='0'&&w.z[c]==1)continue;
   int Rx=w.c(0,c,r),Ry=w.c(c,L,r);int two=0;for(int k=c+1;k<L-1;k++)two+=w.s[k]=='0';two+=(w.s[c]=='1')+(w.s[L-1]=='1');bool me=(s>c&&s<L-1)?w.s[s]=='0':w.s[s]=='1';bool only=two==1&&me;
   for(int t=0;t<Ry;t++)if(!(only&&t%2)){out[t+Rx]=1;out[t]=1;}}return out;}
 BS direct(int s)const{BS out;int r=s&1;auto&X=El[id(0,s+1)];int P=w.c(0,s+1,r);if(s==L-1)return X;auto&Y=Ef[id(s+1,L)];int Q=w.c(s+1,L,!r),Yr=w.c(s+1,L,r);for(int a=0;a<P;a++)if(X[a]){int d=P-1-a;if(d<Q&&Y[d])out[a]=1;if(a<Q&&Y[Q-1-a])out[a+Yr]=1;}return out;}
 // B|M as centre: B small exact piece around v, M right of it by S1
 void four(int s,const BS&need,BS&out)const{int r=s&1;int R=w.c(0,L,r);auto done=[&](){return ((out|rev(out,R))&need)==need;};
  for(int len=2;len<=12;len++)for(int i=max(0,s-len+1);i<=s;i++){int j=i+len;if(j>=L||w.n(i,j)>BN)continue;W x=w.sub(i,j);auto it=tri.find({(1ull<<x.L)|x.b,s-i});if(it==tri.end())continue;int F=w.c(i,j,i&1),G=w.c(i,j,(j-1)&1);
   for(int k=j+1;k<=L;k++){int QM=w.c(j,k,j&1),Mp=w.c(j,k,i&1),Mr=w.c(j,k,r),Bz=w.c(i,j,(k-1)&1);auto&M=S1[id(j,k)];
    for(auto&h:it->second.v){ int d=G-1-h[2]; if(d<QM&&M[d].any())centre(i,k,s,h[0],M[d]<<Bz,true,h[1],out); d=QM-1-h[2]; if(d>=0&&M[d].any())centre(i,k,s,h[0]+Mp,M[d],true,h[1]+Mr,out);}
    if(done())return;}}}
 BS small(int s)const{BS out;for(int i=0;i<=s;i++)for(int j=s+1;j<=L;j++){if(w.n(i,j)>BN)continue; if(i==s||j==s+1)continue; W x=w.sub(i,j);auto it=tri.find({(1ull<<x.L)|x.b,s-i});if(it==tri.end())continue; for(auto&h:it->second.v){BS q;q[h[2]]=1;centre(i,j,s,h[0],q,true,h[1],out);}}return out;}
};
static bool CK=getenv("CK");static atomic<long> cl[4];static atomic<int> pr2;
// 0: v in neither long end piece; 1: in one only, with at most t nodes before v and at most t nodes of v's side in that piece; 3: x (or y) has the shape of the parity exception; 2: not described
static int cls(const Wd&w,int s,int t){int L=w.L,r=s&1,R=w.c(0,L,r),O=w.c(0,L,!r);int K=max(R,O),side=R>=O?!r:r;int e=0,c=L;for(int j=1;j<L;j++)if(((j-1)&1)==side&&w.n(0,j)<=K)e=j;for(int j=L-1;j>0;j--)if((j&1)==side&&w.n(j,L)<=K)c=j;
 bool a=s<e,b=s>=c;if(!a&&!b)return 0; auto bad=[&](int i,int j){return w.z[j]-w.z[i]<=1;}; // complement or piece nearly all leafed: parity exceptions possible
 bool A=a&&w.c(0,e,r)<=t&&w.n(0,s)<=t,B=b&&w.c(c,L,r)<=t&&w.n(s+1,L)<=t; if((!a||A)&&(!b||B))return 1; if((a&&!A&&(bad(e,L)||bad(0,e)||bad(0,s)))||(b&&!B&&(bad(0,c)||bad(c,L)||bad(s+1,L))))return 3; return 2;}
int main(int c,char**v){T.load(v[1]);int show=atoi(v[2]);MID=atoi(v[3]);BN=atoi(v[4]);{vector<W> B;for(int n=1;n<=BN;n++)gen(n,B);
#pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<B.size();i++)enumB(B[i]);}
 vector<string> ws;string s;while(cin>>s)ws.push_back(s);long tot=0,mis=0,needB=0,h1=0,h2=0;int pr=0;map<int,long> where;
#pragma omp parallel for schedule(dynamic,1) reduction(+:tot,mis,needB,h1,h2)
 for(size_t i=0;i<ws.size();i++){Wd w(ws[i]);string rs(ws[i].rbegin(),ws[i].rend());Wd rw(rs);int L=w.L;Solve A(w),B(rw);int two=w.z[L-1]-w.z[1]+(rs[0]=='1')+(rs[L-1]=='1');
  for(int s=0;s<L;s++){int R=w.c(0,L,s&1);bool only=two==1&&((s&&s<L-1)?w.s[s]=='0':w.s[s]=='1');BS need=lowmask(R);if(only)for(int k=1;k<R;k+=2)need[k]=0;BS o;if(HS){o=A.hstep(s)|B.hstep(L-1-s);o|=rev(o,R);h1+=(need&~o).count();o|=A.direct(s)|B.direct(L-1-s);o|=rev(o,R);h2+=(need&~o).count();if(CK)for(int t=0;t<=(R-1)/2;t++)if(need[t]&&!o[t]){int k=cls(w,s,t);cl[k]++;if(k==2&&pr2++<8)printf("  UNDESCRIBED %s step %d place %d\n",ws[i].c_str(),s,t);}if((need&~o).any()){o|=A.firstOfM(s)|A.firstOfY(s)|B.firstOfM(L-1-s)|B.firstOfY(L-1-s);o|=rev(o,R);}}else{o=A.firstOfM(s)|A.firstOfY(s)|B.firstOfM(L-1-s)|B.firstOfY(L-1-s);o|=rev(o,R);}
   if(only&&(o&~need).any())printf("CONTRADICTION %s %d\n",ws[i].c_str(),s);
   BS m=need&~o;tot+=need.count();if(m.any()&&BN){needB+=m.count();o|=A.small(s);o|=rev(o,R);m=need&~o;if(m.any()){if(FOUR){A.four(s,need,o);o|=rev(o,R);if((need&~o).any()){B.four(L-1-s,need,o);o|=rev(o,R);}}m=need&~o;}}
   if(m.any()){mis+=m.count();
#pragma omp critical
   {where[10*s/L]+=m.count();if(pr++<show){printf("  %s step %d/%d R%d other%d missing %d:",ws[i].c_str(),s,L,R,w.c(0,L,!(s&1)),(int)m.count());int k=0;for(int t=0;t<R;t++)if(m[t]&&k++<10)printf(" %d",t);puts("");}}}}}
 if(CK)printf("left, t in the lower half: middle %ld, poor end %ld, parity shapes %ld, UNDESCRIBED %ld; ",cl[0].load(),cl[1].load(),cl[3].load(),cl[2].load());if(HS)printf("after H-step %ld, after N|N %ld; ",h1,h2);printf("words %zu pairs %ld needed B %ld not reached %ld (%.4f%%)",ws.size(),tot,needB,mis,100.*mis/tot);for(auto&k:where)printf(" %d:%ld",k.first,k.second);puts("");}
