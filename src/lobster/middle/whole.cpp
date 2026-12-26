// End-to-end: for random long words build a WHOLE labelling for random pairs (p,q) from the layouts of the three tools and test it from the definition.
// Pieces are labelled by ../anyletters/build.cpp (its own search and tools).   usage: whole TABDIR seed seconds n1 n2 kind K   (see notes/lobster_middle_26dec.md, section "How to run")
#include "core.h"
#undef assert
namespace tb {
#include "tb.inc"
}
#include <chrono>
typedef vector<int> VI;
static VI piece(const string&w,int e,int f){tb::Lob T(w);int n=T.n(),s=(w.size()-1)&1,A=T.c[0],B=T.c[s];VI r;if(w.size()==1){if(e!=f)return r;r=tb::whole(w,e,f,1000,5);if(w=="0")r={0};return r;}
 if(n<=25){for(long l=2000;l<=20000000&&r.empty();l*=10)r=tb::whole(w,e,f,l,6);return r;}
 if(tb::promised(e,f))return tb::label(w,e,f);r=tb::label(w,A-1-e,B-1-f);for(size_t z=0;z<r.size();z++)r[z]=T.c[T.col[z]]-1-r[z];return r;}
static VI turnword(const string&w,const VI&a){string rw(w.rbegin(),w.rend());tb::Lob X(rw),Y(w);VI o(a.size());int L=w.size();for(int i=0;i<L;i++)for(int z=0;z<=w[i]-'0';z++)o[Y.sp[i]+z]=a[X.sp[L-1-i]+z];return o;}
static VI fromlay(const string&w,const Lay&g){Word W(w);VI out;int inv[8];for(int t=0;t<g.r;t++)inv[g.ord[t]]=t;int lo[8][2],a=0,b=0;for(int l=0;l<g.r;l++){int t=inv[l];lo[t][0]=a;lo[t][1]=b;a+=W.c(0,g.cut[t],g.cut[t+1]);b+=W.c(1,g.cut[t],g.cut[t+1]);}
 for(int t=0;t<g.r;t++){string x=w.substr(g.cut[t],g.cut[t+1]-g.cut[t]);VI r=piece(x,g.e[t],g.f[t]);if(r.empty())return r;tb::Lob X(x);for(int v=0;v<X.n();v++)out.push_back(r[v]+lo[t][(X.col[v]+g.cut[t])&1]);}return out;}
struct CU{int a,c,b,e1,e2,f1,f2,rp,rq,k,h,U,V;};
int main(int c,char**v){loadtabs(v[1]);mt19937 g(atoi(v[2]));tb::g.seed(atoi(v[2]));double lim=atof(v[3]);int n1=atoi(v[4]),n2=atoi(v[5]),kd=atoi(v[6]),K=atoi(v[7]);auto t0=chrono::steady_clock::now();map<int,long> done;long un=0,bad=0,exc=0,none=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<lim){string w=randword(g,n1+g()%(n2-n1+1),kd<0?g()%6:kd);Fast F(w);Core C(F);Tree T(w);
  // sample: pairs that no cut reaches first, then a few cut pairs
  vector<array<int,3>> P;for(int p=5;p<F.A-5;p++)for(int q=5;q<F.B-5;q++){if(!F.t&&p==q)continue;if(F.F.boundish(0,F.F.L)&&excluded(T,p,q)){exc++;continue;}int r=F.run(p,q);if(r==2){if(g()%40==0)P.push_back({p,q,2});}else if(r==4){if(g()%4==0)P.push_back({p,q,4});}else P.push_back({p,q,6});}
  shuffle(P.begin(),P.end(),g);if(P.size()>12)P.resize(12);
  for(auto&z:P){int p=z[0],q=z[1];VI r;int fo=0;string W=w;if(z[2]<6){Lay o;F.run(p,q,&o,&fo);if(fo&1)W=string(w.rbegin(),w.rend());r=fromlay(W,o);}
   else{if(!C.run(p,q,K,&fo)){none++;continue;}if(fo&1)W=string(w.rbegin(),w.rend());int P1=p,Q1=q;if(fo&2){P1=F.A-1-p;Q1=F.B-1-q;}if(fo&1)swap(P1,Q1);
     Word X(W);auto&S=C.last;string x=W.substr(0,S.a),m1=W.substr(S.a,S.c-S.a),m2=W.substr(S.c,X.L-S.b-S.c),e=W.substr(X.L-S.b);int m[2]={X.c(0,S.a,S.c),X.c(1,S.a,S.c)};int cs[2]={X.c(0,0,S.a)+X.c(0,X.L-S.b,X.L),X.c(1,0,S.a)+X.c(1,X.L-S.b,X.L)};
     VI r1=piece(m1,m[S.a&1]-1-S.e1,m[(S.c-1)&1]-1-S.e2),r2=piece(m2,S.f1,S.f2);if(r1.empty()||r2.empty()){un++;continue;}
     // F and E: search again with all four spine places fixed, the free sum handled by an extra used sum
     tb::Lob Fo(x),Eo(e,(X.L-S.b)&1);tb::Srch s;s.par.clear();s.col.clear();if(S.a){s.par=Fo.par;s.col=Fo.col;}int nf=s.par.size();if(S.b)for(int u=0;u<Eo.n();u++){s.par.push_back(Eo.par[u]<0?-1:Eo.par[u]+nf);s.col.push_back(Eo.col[u]);}
     int k=s.par.size();bool two=S.a&&S.b;s.c[0]=cs[0];s.c[1]=cs[1];VI at(k,-1),best;{ // plain backtracking
       vector<int> us(2*k+2,0);vector<char> who[2]={vector<char>(cs[0]),vector<char>(cs[1])};function<bool(int)> rec=[&](int i){if(i==k){for(int u=0;u<=k-2;u++)if(!us[u]&&!(two&&u==S.h))return false;return true;}for(int y=0;y<cs[s.col[i]];y++){if(who[s.col[i]][y])continue;if(S.a&&i==0&&y!=S.rp)continue;if(S.a&&i==Fo.sp.back()&&y!=S.U)continue;if(S.b&&i==nf&&y!=S.V)continue;if(S.b&&i==nf+Eo.sp.back()&&y!=S.rq)continue;int t=-1;if(s.par[i]>=0){t=y+at[s.par[i]];if(t>k-2||us[t]||(two&&t==S.h))continue;us[t]=1;}who[s.col[i]][y]=1;at[i]=y;if(rec(i+1))return true;who[s.col[i]][y]=0;at[i]=-1;if(t>=0)us[t]=0;}return false;};if(!rec(0)){un++;continue;}}
     for(int u=0;u<nf;u++)r.push_back(at[u]+m[s.col[u]]);tb::Lob A1(m1,S.a&1),A2(m2,S.c&1);for(int u=0;u<A1.n();u++)r.push_back(r1[u]);for(int u=0;u<A2.n();u++)r.push_back(r2[u]+m[A2.col[u]]+cs[A2.col[u]]);for(int u=nf;u<k;u++)r.push_back(at[u]+m[s.col[u]]);}
   if(r.empty()){un++;continue;}if(fo&1)r=turnword(w,r);if(fo&2){tb::Lob X(w);for(size_t u=0;u<r.size();u++)r[u]=X.c[X.col[u]]-1-r[u];}
   if(tb::test(w,r,p,q))done[z[2]]++;else{bad++;printf("WRONG %s %d %d tool %d form %d\n",w.c_str(),p,q,z[2],fo);}}}
 printf("kind %d, %d..%d nodes: whole labellings built and tested: cut %ld, four %ld, core %ld; wrong %ld; piece not found in time %ld; no tool %ld; pairs excluded by parity %ld\n",kd,n1,n2,done[2],done[4],done[6],bad,un,none,exc);}
