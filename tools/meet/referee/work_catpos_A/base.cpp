// Referee A, catpos. Written from the statement's wording only (WRITEUP section 1 + 3), before reading any writer code.
// For every word w of W(B) (no 000, no 1111, every stretch surplus in [-B,B]) with n nodes keep, for every node v,
// T(w,v) = set of (a,t,b): some alpha-labelling has first spine node on place a, v on place t, last spine node on place b.
// n<=NX : complete enumeration. n>NX : nested joins over EVERY spine edge, both nestings; unmet demands go to a search,
// whose labellings are checked from the definition and fed back. Then n=NT+1..NC: the one-cut lemma, else joins on the fly.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint32_t u32; typedef uint64_t u64;
int B=2,J=5,NX=15,NT=33,NC=53,N0=21; 
struct W{int L=0;u64 bits=0;int n=0;int S[2]={0,0};vector<int> idx,side,off;vector<u32>T; vector<char> Jok; vector<int> first; vector<vector<signed char>> cert;
 int let(int i)const{return bits>>i&1;}
 void init(int l,u64 b,bool alloc=true){L=l;bits=b;first.assign(L,0);n=0;for(int i=0;i<L;i++){first[i]=n;idx.push_back(i);side.push_back(i&1);S[i&1]++;n++;if(let(i)){idx.push_back(i);side.push_back(!(i&1));S[!(i&1)]++;n++;}}
  if(alloc){int o=0;for(int v=0;v<n;v++){off.push_back(o);o+=S[side[v]]*S[0];}T.assign(o,0);}}
 u32*row(int v,int t){return &T[off[v]+t*S[0]];}
 const u32*row(int v,int t)const{return &T[off[v]+t*S[0]];}
 int last()const{return first[L-1];}
 int sb()const{return (L-1)&1;}
};
vector<vector<W>> A; vector<unordered_map<u64,int>> M; // by n; key (1<<L)|bits
inline u64 key(int L,u64 b){return (1ull<<L)|b;}
inline u64 sub(u64 b,int c,int l){return (b>>c)&((1ull<<l)-1);}
bool goodword(int L,u64 b){int r0=0,r1=0;for(int i=0;i<L;i++){if(b>>i&1){r1++;r0=0;}else{r0++;r1=0;}if(r0>2||r1>3)return false;}
 int p=0,lo=0,hi=0;for(int i=0;i<L;i++){if(!(b>>i&1))p+=i&1?-1:1;lo=min(lo,p);hi=max(hi,p);}return hi-lo<=B;}
void gen(int L,u64 b,int n,int N,function<void(int,u64)>f){ if(n==N){f(L,b);return;} for(int k=0;k<2;k++){if(n+1+k>N)continue;u64 c=b|((u64)k<<L);if(!goodword(L+1,c))continue;gen(L+1,c,n+1+k,N,f);}}
void addlab(W&w,const vector<signed char>&x){int a=x[0],b=x[w.last()];for(int v=0;v<w.n;v++){w.row(v,x[v])[a]|=1u<<b;}}
vector<signed char> inv(const W&w,vector<signed char>x){for(int v=0;v<w.n;v++)x[v]=w.S[w.side[v]]-1-x[v];return x;}
bool check(const W&w,const vector<signed char>&x){ // from the definition, on real labels 0..n-1
 vector<int>lab(w.n),seen(w.n,0);for(int v=0;v<w.n;v++){if(x[v]<0||x[v]>=w.S[w.side[v]])return false;lab[v]=w.side[v]==0?x[v]:w.n-1-x[v];if(seen[lab[v]]++)return false;}
 vector<int>d(w.n,0);int e=0;auto E=[&](int u,int v){d[abs(lab[u]-lab[v])]++;e++;};
 for(int i=0;i<w.L;i++){if(i)E(w.first[i-1],w.first[i]);if(w.let(i))E(w.first[i],w.first[i]+1);}
 if(e!=w.n-1)return false;for(int i=1;i<w.n;i++)if(d[i]!=1)return false;
 for(int v=0;v<w.n;v++)if((w.side[v]==0)!=(lab[v]<w.S[0]))return false;return true;}
struct Sol{const W&w;u32 fr[2];u64 sums;vector<signed char>x;long cnt=0,lim=0;bool all;function<void()>cb;bool found=false;mt19937&g;int fv=-1,ft=-1;u32 am,bm;vector<int>par;
 Sol(const W&w_,mt19937&g_):w(w_),g(g_){}
 bool prune(int cur){ // every unused sum must still be reachable by two places not both finished
  u32 f0=fr[0],f1=fr[1]; if(fv>=0&&x[fv]<0){(w.side[fv]?f1:f0)|=1u<<ft;}
  u32 c0=f0,c1=f1; if(w.side[cur])c1|=1u<<x[cur];else c0|=1u<<x[cur];
  u64 r1=0;for(u32 m=c1;m;m&=m-1)r1|=1ull<<(40-__builtin_ctz(m)); // place q at bit 40-q
  for(u64 s=sums;s;s&=s-1){int k=__builtin_ctzll(s); // p+q=k -> p bit, q=k-p -> bit 40-k+p
   if(!((u64)c0&(r1>>(40-k))))return true;}
  return false;}
 void go(int v){ if(found&&!all)return; if(lim&&++cnt>lim)return;
  if(v==w.n){found=true;cb();return;}
  int i=w.idx[v];bool leaf=v!=w.first[i];int pr=leaf?w.first[i]:(i?w.first[i-1]:-1);int s=w.side[v];u32 m=fr[s];
  if(v==fv)m=1u<<ft; if(v==0)m&=am; if(v==w.last())m&=bm;
  if(pr>=0){u64 q=sums>>x[pr];m&=(u32)q;}
  signed char c[32];int k=0;for(;m;m&=m-1)c[k++]=__builtin_ctz(m); if(!all)shuffle(c,c+k,g);
  for(int z=0;z<k;z++){int p=c[z];x[v]=p;u32 of=fr[s];u64 os=sums;fr[s]&=~(1u<<p);if(pr>=0)sums&=~(1ull<<(p+x[pr]));
   int cur=w.first[i];
   if(v+1==w.n||!prune(cur))go(v+1);
   fr[s]=of;sums=os;x[v]=-1;if(found&&!all)return;if(lim&&cnt>lim)return;}
 }
 bool run(int v_,int t_,u32 a_,u32 b_,bool all_,long lim_,function<void()>f){fv=v_;ft=t_;am=a_;bm=b_;all=all_;lim=lim_;cb=f;cnt=0;found=false;fr[0]=(1u<<w.S[0])-1;fr[1]=(1u<<w.S[1])-1;if(fv>=0)fr[w.side[fv]]&=~(1u<<ft);sums=(1ull<<(w.n-1))-1;x.assign(w.n,-1);go(0);return found;}
};
// all joins at cut c; if only>=0 just that node. pieces must be in table
void joinc(W&w,int c,int only=-1){int lx=c,ly=w.L-c;u64 bx=sub(w.bits,0,lx),by=sub(w.bits,c,ly);int nx=lx+__builtin_popcountll(bx),ny=ly+__builtin_popcountll(by);
 if(nx>NT||ny>NT)return;const W&x=A[nx][M[nx].at(key(lx,bx))],&y=A[ny][M[ny].at(key(ly,by))];
 int Sx[2]={x.S[0],x.S[1]},Sy[2]={y.S[c&1],y.S[!(c&1)]}; // in w's sides
 int P=(c-1)&1,Q=c&1,sb=w.sb();
 // Ex[p]: mask of a ; Ey[d]: mask of b
 u32 Ex[32]={0},Ey[32]={0};for(int p=0;p<Sx[P];p++)for(int a=0;a<Sx[0];a++)if(x.row(x.last(),p)[a])Ex[p]|=1u<<a;
 for(int d=0;d<Sy[Q];d++)Ey[d]=y.row(0,d)[d];
 for(int v=0;v<w.n;v++){if(only>=0&&v!=only)continue;int s=w.side[v];bool iny=w.idx[v]>=c;
  for(int out=0;out<2;out++){ // out=0: x outside
   for(int d=0;d<Sy[Q];d++){int p=out==0?Sx[P]-1-d:-1;if(out==1)p=Sy[Q]-1-d;if(p<0||p>=Sx[P])continue;
    if(out==1){ /* y outside: d = Sy[Q]-1-p */ }
    int oa=out?Sy[0]:0,ob=out?0:Sx[sb];
    if(iny){int vy=v-w.first[c];int ot=out?0:Sx[s];if(!Ex[p])continue;for(int t=0;t<Sy[s];t++){u32 m=y.row(vy,t)[d];if(!m)continue;m<<=ob;u32*r=w.row(v,t+ot)+oa;for(u32 e=Ex[p];e;e&=e-1)r[__builtin_ctz(e)]|=m;}}
    else{int ot=out?Sy[s]:0;u32 m=Ey[d]<<ob;if(!m)continue;for(int t=0;t<Sx[s];t++){const u32*rx=x.row(v,t);u32*r=w.row(v,t+ot)+oa;for(int a=0;a<Sx[0];a++)if(rx[a]>>p&1)r[a]|=m;}}
   }}}}
bool has(const W&w,int v,int t,u32 am,u32 bm){const u32*r=w.row(v,t);for(;am;am&=am-1)if(r[__builtin_ctz(am)]&bm)return true;return false;}
void masks(const W&w,int v,vector<u32>&am,vector<u32>&bm,int j){u32 fa=(1u<<w.S[0])-1,fb=(1u<<w.S[w.sb()])-1;auto hi=[&](u32 f){return f&~((1u<<j)-1);};auto lo=[&](u32 f,int S){return S>j?(1u<<(S-j))-1:0u;};
 am.clear();bm.clear();if(w.idx[v]>=1){am.push_back(hi(fa));am.push_back(lo(fa,w.S[0]));}else am.push_back(fa);
 if(w.idx[v]<w.L-1){bm.push_back(hi(fb));bm.push_back(lo(fb,w.S[w.sb()]));}else bm.push_back(fb);}
// explicit rebuild of one labelling from the table, for the check from the definition
bool build(const W&w,int v,int t,int a,int b,vector<signed char>&out,mt19937&g){
 for(auto&x:w.cert)if(x[0]==a&&x[v]==t&&x[w.last()]==b){out=x;return true;}
 if(w.n<=NX){Sol s(w,g);return s.run(v,t,1u<<a,1u<<b,false,0,[&]{out=s.x;});}
 vector<int>cs;for(int c=1;c<w.L;c++)cs.push_back(c);shuffle(cs.begin(),cs.end(),g);
 for(int c:cs){int lx=c,ly=w.L-c;u64 bx=sub(w.bits,0,lx),by=sub(w.bits,c,ly);int nx=lx+__builtin_popcountll(bx),ny=ly+__builtin_popcountll(by);const W&x=A[nx][M[nx].at(key(lx,bx))],&y=A[ny][M[ny].at(key(ly,by))];
  int Sx[2]={x.S[0],x.S[1]},Sy[2]={y.S[c&1],y.S[!(c&1)]},P=(c-1)&1,Q=c&1,s=w.side[v];bool iny=w.idx[v]>=c;
  for(int o=0;o<2;o++)for(int d=0;d<Sy[Q];d++){int p=(o?Sy[Q]:Sx[P])-1-d;if(p<0||p>=Sx[P])continue;
   int ax=a-(o?Sy[0]:0),bY=b-(o?0:Sx[w.sb()]),tt=t-(iny?(o?0:Sx[s]):(o?Sy[s]:0));if(ax<0||ax>=Sx[0]||bY<0||bY>=Sy[w.sb()]||tt<0||tt>=(iny?Sy[s]:Sx[s]))continue;
   int vx=iny?x.last():v,tx=iny?p:tt,vy=iny?v-w.first[c]:0,ty=iny?tt:d;
   if(!(x.row(vx,tx)[ax]>>p&1)||!(y.row(vy,ty)[d]>>bY&1))continue;
   vector<signed char>X,Y;if(!build(x,vx,tx,ax,p,X,g)||!build(y,vy,ty,d,bY,Y,g))return false;
   out.assign(w.n,0);for(int u=0;u<w.n;u++){int su=w.side[u];if(u<x.n)out[u]=X[u]+(o?Sy[su]:0);else out[u]=Y[u-x.n]+(o?0:Sx[su]);}return true;}}
 return false;}

// The proof run literally: J(w,v), place t, demand at the left end da (0: not on first J, 1: not on last J, 2: nothing asked), right end db.
long nocutL=0,calls=0;map<int,long> stopsize;
bool proofbuild(int L,u64 b,int v,int t,int da,int db,vector<signed char>&out,mt19937&g){calls++;W w;w.init(L,b,false);
 if(w.n<=NT){const W&z=A[w.n][M[w.n].at(key(L,b))];auto mk=[&](int S,int d)->u32{u32 f=(1u<<S)-1;return d==2?f:d==0?f&~((1u<<J)-1):(S>J?(1u<<(S-J))-1:0u);};u32 a=mk(z.S[0],da),c=mk(z.S[z.sb()],db);const u32*r=z.row(v,t);vector<pair<int,int>>o;for(;a;a&=a-1){int k=__builtin_ctz(a);for(u32 m=r[k]&c;m;m&=m-1)o.push_back({k,__builtin_ctz(m)});}if(o.empty())return false;auto q=o[g()%o.size()];return build(z,v,t,q.first,q.second,out,g);}
 int R=w.side[v],iv=w.idx[v];
 // the cut named in the proof of "a cut exists" first, then any other cut meeting the lemma's hypotheses
 vector<array<int,2>>S(L+1);S[0]={0,0};for(int c=0;c<L;c++){S[c+1]=S[c];S[c+1][c&1]++;if(w.let(c))S[c+1][!(c&1)]++;}
 int c0=0;for(int c=0;c<=L;c++)if(2*S[c][R]-w.S[R]<=0)c0=c;vector<int>cs={iv>c0?c0:iv<c0?c0+1:c0-1};for(int c=2;c<=L-2;c++)cs.push_back(c);
 for(int c:cs){if(c<2||c>L-2)continue;int Sx[2]={S[c][0],S[c][1]},Sy[2]={w.S[0]-Sx[0],w.S[1]-Sx[1]},P=(c-1)&1,Q=c&1;if(min(min(Sx[0],Sx[1]),min(Sy[0],Sy[1]))<J)continue;
  if(Sx[0]+Sx[1]<N0||Sy[0]+Sy[1]<N0)continue;
  u64 bx=sub(b,0,c),by=sub(b,c,L-c);int nx=w.first[c];
  bool form1=iv>c&&Sx[R]<=Sy[R]&&Sy[Q]-Sx[P]<=J,form2=c>=iv+2&&Sx[R]>=Sy[R]&&Sx[P]-Sy[Q]<=J;if(!form1&&!form2)continue;
  int outer=form1?Sx[R]:Sy[R];int tt=t;bool flip=t<outer;int ea=da,eb=db;if(flip){tt=w.S[R]-1-t;if(ea<2)ea^=1;if(eb<2)eb^=1;}
  vector<signed char>X,Y;
  if(form1){if(!proofbuild(L-c,by,v-nx,tt-outer,1,eb==1?1:(iv<L-1?(int)(g()%2):2),Y,g))return false;int d=Y[0];if(d>=Sx[P])return false;
    if(!proofbuild(c,bx,w.first[c-1],Sx[P]-1-d,ea==0?0:(int)(g()%2),2,X,g))return false;}
  else{if(!proofbuild(c,bx,v,tt-outer,ea==1?1:(iv>0?(int)(g()%2):2),1,X,g))return false;int d=X[w.first[c-1]];if(d>=Sy[Q])return false;
    if(!proofbuild(L-c,by,0,Sy[Q]-1-d,2,eb==0?0:(int)(g()%2),Y,g))return false;}
  out.assign(w.n,0);for(int u=0;u<w.n;u++){int s=w.side[u];out[u]=u<nx?X[u]+(form1?0:Sy[s]):Y[u-nx]+(form1?Sx[s]:0);}
  if(flip)out=inv(w,out);return true;}
 nocutL++;stopsize[w.n]++;return false;}
u64 rev(int L,u64 b){u64 r=0;for(int i=0;i<L;i++)if(b>>i&1)r|=1ull<<(L-1-i);return r;}
int main(int argc,char**argv){ if(argc>1)B=atoi(argv[1]);if(argc>2)J=atoi(argv[2]);if(argc>3)NX=atoi(argv[3]);if(argc>4)NT=atoi(argv[4]);if(argc>5)NC=atoi(argv[5]);if(argc>6)N0=atoi(argv[6]);long samples=argc>7?atol(argv[7]):20000;
 A.resize(NC+1);M.resize(NC+1);mt19937 G(12345);long badbuild=0,built=0;
 for(int n=1;n<=NT;n++){double t0=omp_get_wtime();gen(0,0,0,n,[&](int L,u64 b){W w;w.init(L,b);M[n][key(L,b)]=A[n].size();A[n].push_back(move(w));});
  auto&V=A[n];long joinbad=0,nlab=0;
  #pragma omp parallel for schedule(dynamic) reduction(+:joinbad,nlab)
  for(int i=0;i<(int)V.size();i++){W&w=V[i];
   if(n<=NX){mt19937 g(i);Sol s(w,g);s.run(-1,0,~0u,~0u,true,0,[&]{nlab++;if(!check(w,s.x)){fprintf(stderr,"BAD LABEL\n");abort();}addlab(w,s.x);});
     vector<u32>ex=w.T;fill(w.T.begin(),w.T.end(),0);for(int c=1;c<w.L;c++)joinc(w,c);for(size_t k=0;k<ex.size();k++)if(w.T[k]&~ex[k])joinbad++;w.T=ex;}
   else for(int c=1;c<w.L;c++)joinc(w,c);}
  // fullness and demands
  long asked=0,searched=0,found=0,imposs=0,giveup=0,notfull=0,badcert=0,pairsJ=0,pairs=0;
  bool dos=n>NX;
  vector<vector<vector<signed char>>> newc(V.size());
  #pragma omp parallel for schedule(dynamic) reduction(+:asked,searched,found,imposs,giveup,notfull,badcert)
  for(int i=0;i<(int)V.size();i++){W&w=V[i];mt19937 g(777+i);u64 rb=rev(w.L,w.bits);if(dos&&rb<w.bits)continue; // reverse handled by copying
   auto need=[&](int v,int t,u32 am,u32 bm){asked++;if(has(w,v,t,am,bm))return true;if(!dos)return false;if(!am||!bm){imposs++;return false;}searched++;
     Sol s(w,g);bool ok=false;long lim=20000;for(int r=0;r<400&&!ok;r++){ok=s.run(v,t,am,bm,false,lim,[&]{vector<signed char>x=s.x;if(!check(w,x)){badcert++;return;}auto y=inv(w,x);if(!check(w,y))badcert++;addlab(w,x);addlab(w,y);w.cert.push_back(x);w.cert.push_back(y);});if(!ok&&s.cnt<=lim){imposs++;return false;}if(r%20==19)lim*=2;}
     if(ok){found++;if(!has(w,v,t,am,bm))badcert++;return true;}giveup++;return false;};
   for(int v=0;v<n;v++){int S=w.S[w.side[v]];
     if(n>=16)for(int t=0;t<S;t++)if(!need(v,t,(1u<<w.S[0])-1,(1u<<w.S[w.sb()])-1)){notfull++;}
     if(n>=17){vector<u32>am,bm;masks(w,v,am,bm,J);for(int t=0;t<S;t++)for(u32 a:am)for(u32 b:bm)need(v,t,a,b);}}
  }
  if(dos)for(int i=0;i<(int)V.size();i++){W&w=V[i];u64 rb=rev(w.L,w.bits);if(rb>=w.bits){W&r=V[M[n].at(key(w.L,rb))];
     // node map
     vector<int>mp(n);for(int v=0;v<n;v++){int k=w.idx[v];mp[v]=r.first[w.L-1-k]+(v!=w.first[k]);}
     // place sides: reversed word's side 0 is w's side (L-1)&1; places on own side unchanged
     auto cs=w.cert; /* copy: a word may be its own mirror image */ for(auto&x:cs){vector<signed char>z(n);for(int v=0;v<n;v++)z[mp[v]]=x[v];if(!check(r,z))badcert++;addlab(r,z);r.cert.push_back(z);}}}
  // J bits, recomputed for every word incl. reversals
  long bad=0;
  #pragma omp parallel for schedule(dynamic) reduction(+:pairsJ,pairs,bad)
  for(int i=0;i<(int)V.size();i++){W&w=V[i];w.Jok.assign(n,1);vector<u32>am,bm;for(int v=0;v<n;v++){masks(w,v,am,bm,J);for(int t=0;t<w.S[w.side[v]];t++)for(u32 a:am)for(u32 b:bm)if(!has(w,v,t,a,b)){
     if(n>=N0)
     #pragma omp critical
     {printf("JFAIL n=%d word=",n);for(int k=0;k<w.L;k++)putchar('0'+w.let(k));printf(" v=%d t=%d a=%x b=%x mirrorhandled=%d\n",v,t,a,b,(int)(rev(w.L,w.bits)<w.bits));}
     w.Jok[v]=0;}pairs++;pairsJ+=w.Jok[v];}}
  // rebuild random entries explicitly
  if(n>NX&&n>=N0)for(long q=0;q<samples;q++){W&w=V[G()%V.size()];int v=G()%n,t=G()%w.S[w.side[v]];vector<u32>am,bm;masks(w,v,am,bm,J);u32 a=am[G()%am.size()],b=bm[G()%bm.size()];int aa=-1,bb=-1;const u32*r=w.row(v,t);vector<pair<int,int>>c;for(u32 m=a;m;m&=m-1){int k=__builtin_ctz(m);for(u32 z=r[k]&b;z;z&=z-1)c.push_back({k,__builtin_ctz(z)});}if(c.empty())continue;tie(aa,bb)=c[G()%c.size()];vector<signed char>x;built++;if(!build(w,v,t,aa,bb,x,G)||!check(w,x)||x[v]!=t||x[0]!=aa||x[w.last()]!=bb)badbuild++;}
  printf("n=%d words=%zu labellings=%ld join_not_in_exact=%ld asked=%ld searched=%ld found=%ld impossible=%ld giveup=%ld notfull=%ld badcert=%ld J:%ld/%ld rebuilt=%ld bad=%ld %.1fs\n",n,V.size(),nlab,joinbad,asked,searched,found,imposs,giveup,notfull,badcert,pairsJ,pairs,built,badbuild,omp_get_wtime()-t0);fflush(stdout);
 }
 // larger sizes
 if(getenv("LARGE")){ long q=atol(getenv("LARGE"));mt19937 g(99);for(int N:{54,55,56,57,58,59,60}){long ok=0,wrong=0;nocutL=0;
   for(long k=0;k<q;k++){int L;u64 b;int n;double p=0.2+0.7*(g()%1000)/1000.;for(;;){L=0;b=0;n=0;while(n<N){int o=(g()%1000)/1000.<p;if(n+1+o>N)o=0;u64 c=b|((u64)o<<L);if(!goodword(L+1,c)){c=b|((u64)!o<<L);if(n+2-o>N||!goodword(L+1,c))break;o=!o;}b=c;L++;n+=1+o;}if(n==N&&L<60)break;}
    W w;w.init(L,b,false);int v=g()%N,t=g()%w.S[w.side[v]],da=w.idx[v]?g()%2:2,db=w.idx[v]<L-1?g()%2:2;vector<signed char>x;if(!proofbuild(L,b,v,t,da,db,x,g))continue;
    int S0=w.S[0],Sb=w.S[w.sb()],a=x[0],z=x[w.last()];bool good=check(w,x)&&x[v]==t&&(da==2||(da==0?a>=J:a<S0-J))&&(db==2||(db==0?z>=J:z<Sb-J));if(good)ok++;else wrong++;}
   printf("literal proof, %d nodes: asked %ld built and checked %ld wrong %ld no usable cut %ld\n",N,q,ok,wrong,nocutL);fflush(stdout);}
  for(auto&p:stopsize)printf("stopped at a piece of %d nodes: %ld\n",p.first,p.second);
  long jo=0,jb=0;for(long k=0;k<q;k++){int n1=16+g()%(NT-15),n2=16+g()%(NT-15);W&X=A[n1][g()%A[n1].size()],&C=A[n2][g()%A[n2].size()];int b=g()%n1,c=g()%n2;
    // b at depth 0 in X (outside), c on place 0 in C (inside); sides of C are taken so that c is opposite b
    auto pick=[&](W&w,int v,int t,vector<signed char>&x){const u32*r=w.row(v,t);vector<pair<int,int>>o;for(int a=0;a<w.S[0];a++)for(u32 m=r[a];m;m&=m-1)o.push_back({a,__builtin_ctz(m)});if(o.empty())return false;auto p=o[g()%o.size()];return build(w,v,t,p.first,p.second,x,g);};
    vector<signed char>x,y;if(!pick(X,b,X.S[X.side[b]]-1,x)||!pick(C,c,0,y)){jb++;continue;}
    int N=n1+n2,flip=C.side[c]==X.side[b];vector<int>side(N),pl(N),lab(N);int low=0;for(int u=0;u<n1;u++){side[u]=X.side[u];pl[u]=x[u];}for(int u=0;u<n2;u++){side[n1+u]=C.side[u]^flip;pl[n1+u]=y[u]+X.S[side[n1+u]];}
    for(int u=0;u<N;u++)low+=side[u]==0;vector<int>seen(N,0),d(N,0);bool ok=true;for(int u=0;u<N;u++){lab[u]=side[u]?N-1-pl[u]:pl[u];if(lab[u]<0||lab[u]>=N||seen[lab[u]]++)ok=false;if((lab[u]<low)!=(side[u]==0))ok=false;}
    if(ok){auto E=[&](int u,int v){d[abs(lab[u]-lab[v])]++;};auto T=[&](W&w,int o){for(int i=0;i<w.L;i++){if(i)E(o+w.first[i-1],o+w.first[i]);if(w.let(i))E(o+w.first[i],o+w.first[i]+1);}};T(X,0);T(C,n1);E(b,n1+c);for(int i=1;i<N;i++)if(d[i]!=1)ok=false;}
    (ok?jo:jb)++;}
  printf("two caterpillars (16..%d nodes each) joined by a random edge: labellings correct %ld, wrong or missing %ld\n",NT,jo,jb);return 0;}
 bool allprev=true;for(int n=N0;n<=NT;n++)for(auto&w:A[n])for(char c:w.Jok)allprev&=c;printf("J for all pairs at sizes %d..%d: %s\n",N0,NT,allprev?"yes":"NO");
 for(int n=NT+1;n<=NC;n++){double t0=omp_get_wtime();vector<pair<int,u64>>ws;gen(0,0,0,n,[&](int L,u64 b){if(rev(L,b)>=b)ws.push_back({L,b});});long pairs=0,nocut=0,fail=0;
  auto Jp=[&](int L,u64 b,int m,int v){if(m<=NT)return (bool)A[m][M[m].at(key(L,b))].Jok[v];return allprev;};
  #pragma omp parallel for schedule(dynamic,16) reduction(+:pairs,nocut,fail)
  for(int i=0;i<(int)ws.size();i++){W w;w.init(ws[i].first,ws[i].second,false);
   for(int v=0;v<n;v++){pairs++;int R=w.side[v],iv=w.idx[v];bool ok=false;
    int Sx[2]={0,0};for(int c=1;c<w.L&&!ok;c++){int s=(c-1)&1;Sx[s]++;if(w.let(c-1))Sx[!s]++;int Sy[2]={w.S[0]-Sx[0],w.S[1]-Sx[1]};if(min(min(Sx[0],Sx[1]),min(Sy[0],Sy[1]))<J)continue;int P=s,Q=!s;int nx=Sx[0]+Sx[1],ny=n-nx;
     u64 bx=sub(w.bits,0,c),by=sub(w.bits,c,w.L-c);
     if(iv>c&&c>=2&&Sx[R]<=Sy[R]&&Sy[Q]-Sx[P]<=J&&Jp(w.L-c,by,ny,v-w.first[c])&&Jp(c,bx,nx,w.first[c-1]))ok=true;
     if(!ok&&c>=iv+2&&c<=w.L-2&&Sx[R]>=Sy[R]&&Sx[P]-Sy[Q]<=J&&Jp(c,bx,nx,v)&&Jp(w.L-c,by,ny,0))ok=true;}
    if(ok)continue;nocut++;
    W z;z.init(w.L,w.bits);for(int c=1;c<z.L;c++)joinc(z,c,v);vector<u32>am,bm;masks(z,v,am,bm,J);bool g=true;for(int t=0;t<z.S[R];t++)for(u32 a:am)for(u32 b:bm)if(!has(z,v,t,a,b))g=false;
    if(!g){fail++;
     #pragma omp critical
     {printf("OPEN n=%d word=",n);for(int k=0;k<z.L;k++)putchar('0'+z.let(k));printf(" v=%d\n",v);}}}}
  allprev&=fail==0;printf("n=%d words(one of each mirror pair)=%zu pairs=%ld no_usable_cut=%ld open_after_joins=%ld %.1fs\n",n,ws.size(),pairs,nocut,fail,omp_get_wtime()-t0);fflush(stdout);}
}
