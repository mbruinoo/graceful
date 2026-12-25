// Limit, no induction, v may also be a leaf (N on both sides is NOT used). Tests hand-made recipes H against random curves; prints instances none of them reaches and what the full search uses there.
#define NOMAIN
#include "direct.cpp"
static D mr(D a,D b){return min(a,b);} 
// curve given; mirror
static Inst mir(const Inst&I){ Inst J; size_t k=I.C.m.size(); J.C.m={0};J.C.r={0}; for(size_t i=k-1;i>0;i--){ J.C.m.push_back(1-I.C.m[i-1]); J.C.r.push_back(I.Rt-I.C.r[i-1]); } J.Rt=I.Rt;J.t=I.t;J.xv=1-I.xv; return J; }
static D H1(const Inst&I,int which,string*nm=nullptr){ const Curve&C=I.C; D x=I.xv,xr=C.R(x),xo=x-xr,R=I.Rt,O=1-R,t=I.t,b=-1; auto up=[&](D v,const char*s){ if(v>b){b=v;if(nm)*nm=s;} };
 // I: X'|M|B|Y, M<B<X'<Y, M_R=t
 if((which&1)&&xr>t){ D c=C.inv(xr-t),m=x-c,p=xr-t,q=c-p; D s=max(p,q)-MU*m; D y1=(R-xr)-q,y2=(O-xo)-p; up(min(s,max(y1,y2)),"I"); }
 // R1: X'|M1|B|M2|Y, M2<X'<B<M1<Y
 if(which&2) for(int g=1;g<=40;g++){ D c=x*g/40,p=C.R(c),q=c-p; if(p>=t||xr+t-p>=R) continue; D e=C.inv(xr+t-p),m2=e-x,m2o=m2-(t-p); D s=g==40?1:max(p,q)-MU*(x-c); D a=max(min(q-MU*m2,t-p-q),min(p-MU*m2,m2o-p)); D yr=R-xr-(t-p),yo=O-xo-m2o; up(min(s,min(a,max(yr-xo,yo-xr))),g==40?"L1":"R1"); }
 // R2: X'|M1|B|M2|Y, X'<M2<B<M1<Y
 if(which&4) for(int g=1;g<=40;g++){ D c=x*g/40,p=C.R(c),q=c-p; if(p>=t||xr+t-p>=R) continue; D e=C.inv(xr+t-p),m2=e-x,m2r=t-p,m2o=m2-m2r,m1=x-c,m1r=xr-p,m1o=m1-m1r; D s=max(p-m2o,q-m2r)-MU*m1; D yr=R-xr-m2r,yo=O-xo-m2o; up(min(s,max(yr-m1o,yo-m1r)-MU*m2),"R2"); }
 return b; }
int main(int ac,char**av){ D secs=atof(av[1]); int which=atoi(av[2]); D thr=atof(av[3]); MU=.26; mt19937_64 g(7); uniform_real_distribution<D> U(0,1); for(int nb=3;nb<=5;nb++){ int p[6]; iota(p,p+nb,0); do{ Lay l; l.k=nb-2; copy(p,p+nb,l.h); if(sepm(p,0,nb-1,l)) for(int bi=1;bi<nb-1;bi++){ Lt T{l,nb,bi,{}}; for(int j=0;j<nb;j++) T.low.push_back(p[j]<p[bi]); LT.push_back(T);} }while(next_permutation(p,p+nb)); }
 setenv("NON","1",1); D t0=omp_get_wtime(); long tot=0,bad=0; map<string,int> cnt; int shown=0; while(omp_get_wtime()-t0<secs){ int ns=1+g()%4; vector<D> b(ns-1),sl(ns); for(auto&q:b)q=U(g); sort(b.begin(),b.end()); D a[3]={1/3.,.5,2/3.}; for(auto&q:sl)q=g()%2?a[g()%3]:1/3.+U(g)/3; Inst I; I.C.m={0};I.C.r={0}; bool ok=true; for(int i=0;i<ns;i++){ D e=i<ns-1?b[i]:1; if(e<=I.C.m.back()+1e-6){ok=false;break;} I.C.r.push_back(I.C.r.back()+(e-I.C.m.back())*sl[i]); I.C.m.push_back(e);} if(!ok) continue; I.Rt=I.C.r.back(); I.t=I.Rt/2*(.2+.8*(g()%3?U(g):1)); I.xv=U(g); Inst J=mir(I); if(I.xv<=I.t*1.05||1-I.xv<=I.t*1.05) continue; tot++; string n1; D v=max(H1(I,which),H1(J,which)); if(v>=thr*I.t) continue; bad++; if(shown<atoi(av[4])){ shown++; Bst B=roomD(I,24); printf("%.4f x %.3f xR %.3f t %.3f R %.3f t/R %.2f yR/t %.2f curve",v,I.xv,I.C.R(I.xv),I.t,I.Rt,I.t/I.Rt,(I.Rt-I.C.R(I.xv))/I.t); for(size_t i=1;i<I.C.m.size();i++) printf(" %.2f:%.2f",I.C.m[i],(I.C.r[i]-I.C.r[i-1])/(I.C.m[i]-I.C.m[i-1])); printf(" | %.4f %s\n",B.r,B.how.c_str()); cnt[B.how]++; } }
 printf("instances with |X|,|Y'| > t: %ld, not reached %ld\n",tot,bad); vector<pair<int,string>> o; for(auto&p:cnt)o.push_back({p.second,p.first}); sort(o.rbegin(),o.rend()); for(size_t i=0;i<o.size()&&i<12;i++) printf(" %s %d;",o[i].second.c_str(),o[i].first); puts(""); }
