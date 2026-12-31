// referee check of section 3 matching lemma (distinct_B_31dec). Own code.
#include <bits/stdc++.h>
using namespace std;
typedef array<int,3> T;
struct H{int N=0;vector<T>F;};
static mt19937_64 R(12345);
static double U(){return (R()>>11)*(1.0/9007199254740992.0);}
void stats(const H&h,vector<int>&deg,int&D,int&P){deg.assign(h.N,0);unordered_map<long long,int>c;D=0;P=0;
 for(auto&t:h.F){for(int a:t)D=max(D,++deg[a]);for(int i=0;i<3;i++){int a=t[i],b=t[(i+1)%3];if(a>b)swap(a,b);P=max(P,++c[(long long)a*h.N+b]);}}}
// generators
H randreg(int n,int D){H h;h.N=3*n;vector<int>p(n),q(n);iota(p.begin(),p.end(),0);q=p;set<pair<int,int>>s1,s2,s3;
 for(int k=0;k<D;k++){shuffle(p.begin(),p.end(),R);shuffle(q.begin(),q.end(),R);for(int i=0;i<n;i++)h.F.push_back({i,n+p[i],2*n+q[i]});}return h;}
H arith(int n,int D){H h;h.N=3*n;for(int x=0;x<n;x++)for(int t=1;t<=D;t++)h.F.push_back({x,n+(x+t)%n,2*n+(x+2*t)%n});return h;}
// codegree k: nodes in families of k siblings, triples (c,x,d) with x=y(family)+d
H sib(int fam,int k,int n,int D){H h;int nc=fam*k;h.N=nc+2*n;
 for(int f=0;f<fam;f++){int y=R()%n;set<int>ds;while((int)ds.size()<D)ds.insert(R()%n);
  for(int i=0;i<k;i++)for(int d:ds)h.F.push_back({f*k+i,nc+(y+d)%n,nc+n+d});}return h;}
// disjoint small dense blocks (cyclic, each of odd size m)
H blocks(int nb,int m,int D){H h;h.N=3*nb*m;for(int b=0;b<nb;b++){int o=3*b*m;for(int x=0;x<m;x++)for(int t=0;t<D;t++)h.F.push_back({o+x,o+m+(x+t)%m,o+2*m+(x+2*t)%m});}return h;}
// control: codegree D/2: four triples on six points (pairwise meeting), each taken t times
H ctrl(int nb,int t){H h;h.N=6*nb;for(int b=0;b<nb;b++){int o=6*b;T f[4]={{0,1,2},{0,3,4},{1,3,5},{2,4,5}};for(auto&x:f)for(int i=0;i<t;i++)h.F.push_back({o+x[0],o+x[1],o+x[2]});}return h;}
H thin(H h,double keep){H g;g.N=h.N;for(auto&t:h.F)if(U()<keep)g.F.push_back(t);return g;}
// the proof's regularisation, literally
H regularise(const H&h,int D){H g;int r=D+1;if(r%2==0)r++;vector<int>deg(h.N,0);for(auto&t:h.F)for(int a:t)deg[a]++;
 g.N=3*r*h.N;auto id=[&](int i,int z,int v){return (i*r+z)*h.N+v;};
 // fixed copy (0,0) first
 for(int i=0;i<3;i++)for(int z=0;z<r;z++)for(auto&t:h.F)g.F.push_back({id(i,z,t[0]),id(i,z,t[1]),id(i,z,t[2])});
 for(int v=0;v<h.N;v++)for(int t=1;t<=D-deg[v];t++)for(int z=0;z<r;z++)g.F.push_back({id(0,z,v),id(1,(z+t)%r,v),id(2,(z+2*t)%r,v)});
 return g;}
// the proof's bites
struct Res{vector<char>matched;vector<int>sel;double maxdel=0,pT=1;int T_=0;};
Res nibble(const H&g,int D,int P,double eps,double stopc){
 Res res;res.matched.assign(g.N,0);vector<char>alive(g.N,1),sel;vector<int>live(g.F.size());iota(live.begin(),live.end(),0);
 vector<int>deg(g.N),cnt(g.N),hit(g.N);double p=1,stop=stopc*cbrt((double)P/D);
 while(p>stop){
  double Di=p*p*D;fill(deg.begin(),deg.end(),0);for(int f:live)for(int a:g.F[f])deg[a]++;
  double sum=0;int na=0;double del=0;for(int v=0;v<g.N;v++)if(alive[v]){double e=fabs(deg[v]/Di-1);del=max(del,e);sum+=e;na++;}
  res.maxdel=max(res.maxdel,na?sum/na:0);
  double x=min(1.0,eps/Di);
  // s: common survival probability (proof: fixed by delta; here the smallest escape probability over the bulk)
  double dl=na?min(0.5,3*sum/na):0; double s=1-eps*(1+dl);
  vector<int>S;fill(cnt.begin(),cnt.end(),0);for(int f:live)if(U()<x){S.push_back(f);for(int a:g.F[f])cnt[a]++;}
  for(int f:S){bool ok=1;for(int a:g.F[f])ok&=cnt[a]==1;if(ok){res.sel.push_back(f);for(int a:g.F[f])res.matched[a]=1;}}
  for(int v=0;v<g.N;v++)if(alive[v]){if(cnt[v])alive[v]=0;else{double esc=pow(1-x,deg[v]);if(esc>s&&U()<1-s/esc)alive[v]=0;}}
  int w=0;for(int f:live){auto&t=g.F[f];if(alive[t[0]]&&alive[t[1]]&&alive[t[2]])live[w++]=f;}live.resize(w);
  p*=s;res.T_++;
 }
 res.pT=p;return res;}
double greedy(const H&h){vector<int>o(h.F.size());iota(o.begin(),o.end(),0);shuffle(o.begin(),o.end(),R);vector<char>u(h.N,0);int c=0;
 for(int f:o){auto&t=h.F[f];if(!u[t[0]]&&!u[t[1]]&&!u[t[2]]){for(int a:t)u[a]=1;c+=3;}}return 1-(double)c/h.N;}
void run(const char*name,H h,double eps,bool reg){
 vector<int>deg;int D,P;stats(h,deg,D,P);
 double def=0;for(int d:deg)def+=1-(double)d/D;def/=h.N;
 double base=cbrt((double)P/D);
 H g=h;if(reg){g=regularise(h,D);vector<int>gd;int D2,P2;stats(g,gd,D2,P2);int mn=*min_element(gd.begin(),gd.end());
   printf("  regularised: deg %d..%d (D=%d) codeg %d (P=%d) points %d\n",mn,D2,D,P2,P,g.N);assert(mn==D&&D2==D&&P2<=max(P,1));}
 int runs=5;double um=0,um2=0;vector<double>tr(h.F.size(),0);double mdel=0;int Tn=0;double pT=0;
 for(int k=0;k<runs;k++){auto r=nibble(g,D,P,eps,1.0);mdel=max(mdel,r.maxdel);Tn=r.T_;pT=r.pT;
  // matched by a triple of F inside copy (0,0)
  vector<char>m(h.N,0);for(int f:r.sel)if(f<(int)h.F.size()){for(int a:h.F[f])m[a%h.N]=1;tr[f]+=1;}
  int c=0,c2=0;for(int v=0;v<h.N;v++)c+=!m[v];for(int v=0;v<h.N;v++)c2+=!r.matched[v];um+=(double)c/h.N;um2+=(double)c2/h.N;}
 um/=runs;um2/=runs;double mean=0;for(double x:tr)mean+=x;mean=mean/tr.size()/runs*D;
 double gr=greedy(h);
 printf("%-22s D=%4d P=%3d |F|=%8zu (P/D)^1/3=%.3f def=%.3f | nibble unmatched=%.3f (by F %.3f, minus def %.3f, /base %.2f) D*Pr[triple]=%.3f meandegerr=%.3f T=%d pT=%.3f | greedy unm=%.3f (-def %.3f)\n",
  name,D,P,h.F.size(),base,def,um2,um,um-def,(um-def)/base,mean,mdel,Tn,pT,gr,gr-def);fflush(stdout);
}
int main(){
 for(double eps:{0.1,0.03}){printf("== eps=%g\n",eps);
  for(int D:{27,216,729}) run("random-regular",randreg(D>300?3000:6000,D),eps,false);
  for(int D:{27,216,729}) run("arithmetic P=1",arith(D>300?3001:6001,D),eps,false);
  for(int k:{2,8}) for(int D:{64,256}) run("siblings codeg k",sib(3000/k,k,3000,D),eps,false);
  for(int D:{64,256}) run("dense blocks",blocks(6000/(D+1),D+1,D),eps,false);
  run("control codeg D/2",ctrl(1000,32),eps,false);
  run("control codeg D/2",ctrl(1000,128),eps,false);
  run("thinned irregular+reg",thin(arith(151,30),0.7),eps,true);
  run("thinned irregular+reg",thin(randreg(100,40),0.6),eps,true);
  run("half full/half thin",[]{H a=arith(101,32);H g;g.N=a.N;for(auto&t:a.F)if(t[0]<50||U()<0.3)g.F.push_back(t);return g;}(),eps,true);
 }
}
