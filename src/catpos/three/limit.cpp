// The large-n limit of the piece layouts. Word = curve r(m), slope in [1/3,2/3]; size 1.
// Blocks X | M1..Mk | Y; X,Y by Statement N (end anywhere), Mi by A' (one end extreme, the other mu*m away or more).
// Heights: a separable permutation. Prints how often k = 1,2,3 pieces fail with room DEL, and the layouts used.
#include <bits/stdc++.h>
using namespace std; typedef double D;
static D MU=0.32; static thread_local D DEL=0.004; static int G=40;
struct Curve{ vector<D> m,r; D R(D x)const{ size_t i=1; while(i+1<m.size()&&m[i]<x) i++; return r[i-1]+(r[i]-r[i-1])*(x-m[i-1])/(m[i]-m[i-1]); }
 D inv(D y)const{ size_t i=1; while(i+1<m.size()&&r[i]<y) i++; return m[i-1]+(m[i]-m[i-1])*(y-r[i-1])/(r[i]-r[i-1]); } };
struct Lay{ int nb; int h[6]; int L[6],Rr[6]; bool lowL[6]; }; // edge i between block i and i+1: merge ranges [L..i],[i+1..Rr]
static bool sepmerge(const int*h,int a,int b,Lay&l){ if(a==b) return true; // split into parts with one wholly above
 for(int i=a;i<b;i++){ int mxl=0,mnl=99,mxr=0,mnr=99; for(int j=a;j<=i;j++) mxl=max(mxl,h[j]),mnl=min(mnl,h[j]); for(int j=i+1;j<=b;j++) mxr=max(mxr,h[j]),mnr=min(mnr,h[j]);
  if(mxl<mnr||mxr<mnl){ l.L[i]=a; l.Rr[i]=b; l.lowL[i]=mxl<mnr; return sepmerge(h,a,i,l)&&sepmerge(h,i+1,b,l);} } return false; }
struct Iv{ D lo,hi; bool pt; };
struct Sol{ int lay,vb,vend,sides,opt; vector<D> c; };
static vector<Lay> lays[4];
// block b: sizes br[b],bo[b]; ends: left end side sl, right end side sr (0=R,1=O)
static bool solve(const Curve&C,D xv,D t,int k,Sol&S,int onlylay=-1){
 int nb=k+2; D Rt=C.R(1); D xr=C.R(xv);
 // v = first node of block vb (vend 0) or last node of block vb (vend 1), 1<=vb<=k
 for(int vb=1;vb<=k;vb++) for(int vend=0;vend<2;vend++){
  int vc=vend?vb:vb-1; // cut index (cut i between block i and i+1) at v
  int nfree=k; // cuts 0..k except vc
  vector<int> fr; for(int i=0;i<=k;i++) if(i!=vc) fr.push_back(i);
  for(size_t li=0;li<lays[k].size();li++){ if(onlylay>=0&&(int)li!=onlylay) continue; const Lay&l=lays[k][li];
   bool vfixopts[2]; 
   // enumerate v extreme (0:place 0,1:top) or v interval (2)
   for(int vm=0;vm<3;vm++){
    // coefficient of cut i in sum over blocks lower than vb: block j contributes R(c_j)-R(c_{j-1})
    auto low=[&](int j){return l.h[j]<l.h[vb]|| (vm==1&&j==vb);};
    int solvecut=-1; if(vm<2){ for(int f:fr){ int co=(low(f)?1:0)-(low(f+1)?1:0); if(co){solvecut=f;} } if(solvecut<0) continue; }
    vector<int> gr; for(int f:fr) if(f!=solvecut) gr.push_back(f);
    long tot=1; for(size_t i=0;i<gr.size();i++) tot*=G;
    for(long it=0;it<tot;it++){ D c[6]; c[vc]=xv; long q=it; for(int f:gr){ c[f]=(q%G+0.5)/G; q/=G; }
     if(solvecut>=0){ D s=0; int sc=0; D rc[6]; for(int i=0;i<=k;i++) if(i!=solvecut) rc[i]=C.R(c[i]);
       for(int j=0;j<nb;j++) if(low(j)){ if(j<=k){ if(j==solvecut) sc++; else s+=rc[j]; } else s+=Rt; if(j>0){ if(j-1==solvecut) sc--; else s-=rc[j-1]; } }
       D y=(t-s)*sc; if(y<=0||y>=Rt) continue; c[solvecut]=C.inv(y); }
     bool ok=c[0]>0.0&&c[k]<1; for(int i=1;i<=k&&ok;i++) ok=c[i]>c[i-1]+0.004; if(!ok) continue;
     D br[6],bo[6]; { D pm=0,pr=0; for(int j=0;j<nb;j++){ D m=j<=k?c[j]:1, r=j<=k?C.R(c[j]):Rt; br[j]=r-pr; bo[j]=(m-pm)-(r-pr); pm=m;pr=r; } }
     // sides at cuts: choice bit i: side of z at cut i (0=R,1=O); at vc fixed
     // per block option: 0: left place0,right>=mu ; 1: left top,right<=top-mu; 2: right 0,left>=mu; 3: right top,left<=top-mu
     int bits=1<<(k+1);
     // edges feasible per (side, option left block, option right block)
     static thread_local unsigned char E[6][2][4][4];
     auto val=[&](int j,int right,int side,int o)->Iv{ D P=side?bo[j]:br[j]; if(j==0||j==nb-1) return {0,P,false}; D m=(br[j]+bo[j])*MU;
        bool fixedleft=o<2; bool top=o&1; if((!right)==fixedleft) return top?Iv{P,P,true}:Iv{0,0,true};
        return top?Iv{0,P-m,false}:Iv{m,P,false}; };
     bool any=true;
     for(int i=0;i<=k&&any;i++){ bool an=false; for(int s=0;s<2;s++) for(int a=0;a<4;a++) for(int b=0;b<4;b++){ E[i][s][a][b]=0;
        if(i==vc){ if(vend? s!=0 : s!=1) continue; }
        if((i==0)&&a) continue; if(i==k&&b) continue;
        int sz=s, su=1-s; Iv z=val(i,1,sz,a), u=val(i+1,0,su,b);
        if(z.lo>z.hi||u.lo>u.hi) continue;
        // v condition
        D Pz=sz?bo[i]:br[i], Pu=su?bo[i+1]:br[i+1];
        if(i==vc){ Iv&vv=vend?z:u; int o=vend?a:b; bool vext=vv.pt; int mode=vext?((o&1)?1:0):2; if(mode!=vm) continue;
           if(!vext){ D s0=0; for(int j=0;j<nb;j++) if(l.h[j]<l.h[vb]) s0+=br[j]; D w=t-s0; if(w<vv.lo+DEL||w>vv.hi-DEL) continue; vv.lo=vv.hi=w; vv.pt=true; } }
        D offz=0,offu=0; D zl,zh,ul,uh; bool nz=false,nu=false;
        if(l.lowL[i]){ // depth of z = place of u
          for(int j=l.L[i];j<i;j++) if(l.h[j]>l.h[i]){offz+=sz?bo[j]:br[j];nz=true;} for(int j=i+2;j<=l.Rr[i];j++) if(l.h[j]<l.h[i+1]){offu+=su?bo[j]:br[j];nu=true;}
          zl=Pz-z.hi+offz; zh=Pz-z.lo+offz; ul=u.lo+offu; uh=u.hi+offu;
        } else { for(int j=l.L[i];j<i;j++) if(l.h[j]<l.h[i]){offz+=sz?bo[j]:br[j];nz=true;} for(int j=i+2;j<=l.Rr[i];j++) if(l.h[j]>l.h[i+1]){offu+=su?bo[j]:br[j];nu=true;}
          zl=z.lo+offz; zh=z.hi+offz; ul=Pu-u.hi+offu; uh=Pu-u.lo+offu; }
        bool good; 
        bool z0=z.pt&&fabs(zl)<1e-12, u0=u.pt&&fabs(ul)<1e-12;
        if(z0&&u0) good=true; 
        else if(z0) good= ul<1e-12 && uh>DEL; else if(u0) good= zl<1e-12&&zh>DEL;
        else if(z.pt&&u.pt) good=false;
        else if(z.pt) good= zl>=ul+(ul>1e-12?DEL:0)&&zl<=uh-DEL; else if(u.pt) good= ul>=zl+(zl>1e-12?DEL:0)&&ul<=zh-DEL;
        else good=min(zh,uh)-max(zl,ul)>=2*DEL;
        if(good){E[i][s][a][b]=1;an=true;} } any=an; }
     if(!any) continue;
     // chain over options
     int reach[6][4]={},from[6][4],sd[6][4]; reach[0][0]=1;
     for(int i=0;i<=k;i++) for(int a=0;a<4;a++) if(reach[i][a]) for(int s=0;s<2;s++) for(int b=0;b<4;b++) if(E[i][s][a][b]&&!reach[i+1][b]){reach[i+1][b]=1;from[i+1][b]=a;sd[i+1][b]=s;}
     if(!reach[k+1][0]) continue;
     int cur=0,sides=0,opt=0; for(int i=k+1;i>0;i--){ sides|=sd[i][cur]<<(i-1); opt=opt*4+cur; cur=from[i][cur]; }
     S.lay=li;S.vb=vb;S.vend=vend;S.sides=sides;S.opt=opt;S.c.assign(c,c+k+1); return true; } } } }
 return false; }
// largest room of an instance: bisect DEL
static D room(const Curve&C,D xv,D t,int KM,Sol&S,int&kk){ D lo=-1,hi=0.03; kk=0; auto ok=[&](D d){ DEL=d; Sol T; for(int k=1;k<=KM;k++) if(solve(C,xv,t,k,T)){S=T;kk=k;return true;} return false; };
 if(!ok(1e-6)) return -1; lo=1e-6; while(hi-lo>1e-4){ D m=(lo+hi)/2; if(ok(m)) lo=m; else hi=m; } return lo; }
static string sig(const Sol&S,int k){ string s="h="; for(int j=0;j<k+2;j++) s+=char('0'+lays[k][S.lay].h[j]); s+=" v="+to_string(S.vb)+(S.vend?"end":"start")+" sd="; for(int i=0;i<=k;i++) s+=(S.sides>>i&1)?'O':'R'; s+=" op="; int o=S.opt; for(int j=1;j<=k;j++){s+=char('0'+o%4);o/=4;} s+=" cuts"; char b[20]; for(D z:S.c){sprintf(b," %.3f",z);s+=b;} return s; }
static bool valid(const Curve&C,D xv,D t){ D R=C.R(1),K=max(R,1-R); return t<=R/2+1e-12&&C.R(K)<=t+1e-12&&xv<=t&&xv>0.003; }
static int adversary(int starts,int steps,int seed,int KM){
 #pragma omp parallel for schedule(dynamic)
 for(int it=0;it<starts;it++){ mt19937_64 rg(seed*7919ull+it); uniform_real_distribution<D> U(0,1); normal_distribution<D> Nn(0,1);
  int ns=2+it%4; vector<D> b(ns-1),sl(ns); D xf,tf; Curve C; D xv,t;
  auto build=[&](const vector<D>&b,const vector<D>&sl,D xf,D tf)->bool{ C.m={0};C.r={0}; vector<D> bb=b; bb.push_back(1); for(int i=0;i<ns;i++){ if(bb[i]<=C.m.back()+1e-6) return false; C.r.push_back(C.r.back()+(bb[i]-C.m.back())*sl[i]); C.m.push_back(bb[i]); } t=C.R(1)/2*tf; xv=t*xf; return valid(C,xv,t); };
  do{ for(auto&x:b)x=U(rg); sort(b.begin(),b.end()); for(auto&x:sl){ D a[3]={1/3.,.5,2/3.}; x=rg()%3?a[rg()%3]:1/3.+U(rg)/3;} xf=rg()%3?U(rg):1; tf=rg()%2?1:0.5+U(rg)/2; }while(!build(b,sl,xf,tf));
  Sol S,Sb; int kk,kb; D cur=room(C,xv,t,KM,S,kk); Sb=S;kb=kk; Curve Cb=C; D xb=xv,tb=t;
  for(int s=0;s<steps;s++){ auto b2=b;auto s2=sl;D x2=xf,t2=tf; D sc=0.1*pow(0.02,U(rg)); int w=rg()%4; if(w==0) b2[rg()%b2.size()]+=sc*Nn(rg); else if(w==1){ D&q=s2[rg()%ns]; q=min(2/3.,max(1/3.,q+sc*Nn(rg)*1.5)); } else if(w==2) x2=min(1.,x2+3*sc*Nn(rg)); else t2=min(1.,t2+sc*Nn(rg));
    if(x2<=0||!build(b2,s2,x2,t2)) continue; D v=room(C,xv,t,KM,S,kk); if(v<=cur){ cur=v;b=b2;sl=s2;xf=x2;tf=t2;Sb=S;kb=kk;Cb=C;xb=xv;tb=t; if(cur<0) break; } }
  #pragma omp critical
  { printf("room %.4f x=%.4f t=%.4f R=%.4f curve",cur,xb,tb,Cb.R(1)); for(size_t i=1;i<Cb.m.size();i++) printf(" %.4f %.4f",Cb.m[i],(Cb.r[i]-Cb.r[i-1])/(Cb.m[i]-Cb.m[i-1])); if(cur>0) printf(" | %s",sig(Sb,kb).c_str()); puts(""); fflush(stdout); } }
 return 0; }
int main(int ac,char**av){ int N=ac>1?atoi(av[1]):2000; int seed=ac>2?atoi(av[2]):1; if(getenv("MU"))MU=atof(getenv("MU")); if(getenv("DEL"))DEL=atof(getenv("DEL")); if(getenv("G"))G=atoi(getenv("G")); int KM=getenv("KM")?atoi(getenv("KM")):3; bool ALL=getenv("ALL");
 for(int k=1;k<=3;k++){ int p[6]; int nb=k+2; for(int i=0;i<nb;i++)p[i]=i; do{ Lay l; l.nb=nb; copy(p,p+nb,l.h); if(sepmerge(p,0,nb-1,l)) lays[k].push_back(l);}while(next_permutation(p,p+nb)); }
 if(getenv("ADV")) return adversary(N,atoi(getenv("ADV")),seed,KM);
 long cnt=0,f[4]={}; map<string,int> used[4]; 
 #pragma omp parallel
 {
 #pragma omp for schedule(dynamic)
 for(int it=0;it<N;it++){ mt19937_64 rg(seed*1000003ull+it); uniform_real_distribution<D> U(0,1);
  Curve C; D xv,t; bool got=false; for(int tr=0;tr<100000&&!got;tr++){ int ns=1+rg()%5; vector<D> b{0,1}; for(int i=1;i<ns;i++) b.push_back(U(rg)); sort(b.begin(),b.end());
    C.m=b; C.r.assign(ns+1,0); for(int i=1;i<=ns;i++){ D sl[4]={1/3.,.5,2/3.,1/3.+U(rg)/3}; C.r[i]=C.r[i-1]+(b[i]-b[i-1])*sl[rg()%4]; }
    D R=C.R(1),K=max(R,1-R); t=R/2*(rg()%2?1:U(rg)); if(C.R(K)>t) continue; xv=t*(rg()%4?U(rg):1); if(xv<0.01) continue; got=true; }
  if(const char*e=getenv("INST")){ // "xv t b1 s1 b2 s2 ..."
    stringstream ss(e); ss>>xv>>t; if(it>0){ xv*=1+0.0; } C.m={0};C.r={0}; D b1,s1; while(ss>>b1>>s1){ C.r.push_back(C.r.back()+(b1-C.m.back())*s1); C.m.push_back(b1);} got=true; if(t<0) t=C.R(1)/2; }
  if(!got) continue; int need=9; Sol S; for(int k=1;k<=KM;k++) if(solve(C,xv,t,k,S)){need=k;break;}
  #pragma omp critical
  { cnt++; for(int k=1;k<=3;k++) if(need>k) f[k]++; if(need<=3){ string s="h="; for(int j=0;j<need+2;j++) s+=char('0'+lays[need][S.lay].h[j]); s+=" v="+to_string(S.vb)+(S.vend?"end":"start")+" sd="+to_string(S.sides)+" op="; int o=S.opt/1; for(int j=1;j<=need;j++){ s+=char('0'+o%4); o/=4; } used[need][s]++; }
    if(getenv("INST")&&need<=3){ printf("k=%d cuts",need); for(D z:S.c) printf(" %.3f",z); puts(""); }
    if(need>KM){ printf("FAIL t=%.4f xv=%.4f R=%.4f curve",t,xv,C.R(1)); for(size_t i=1;i<C.m.size();i++) printf(" (%.3f,%.3f)",C.m[i],(C.r[i]-C.r[i-1])/(C.m[i]-C.m[i-1])); puts(""); } }
 } }
 printf("instances %ld; not with 1: %ld, 2: %ld, 3: %ld\n",cnt,f[1],f[2],f[3]);
 for(int k=1;k<=3;k++){ vector<pair<int,string>> v; for(auto&p:used[k]) v.push_back({p.second,p.first}); sort(v.rbegin(),v.rend()); for(size_t i=0;i<v.size()&&i<12;i++) printf("k=%d %5d %s\n",k,v[i].first,v[i].second.c_str()); } }
