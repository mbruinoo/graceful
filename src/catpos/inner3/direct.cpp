// Limit problem WITHOUT the induction (no Lemma 1): any node v in the word, any t <= R/2, slope MU. Pieces: X, Y (N), B a point at v, at most two long pieces (A')
// placed anywhere: XBY, XMBY, XBMY, XMMBY, XBMMY, XMBMY; and N on both sides of v. Climbs towards the instance with the least room. Units: n = 1.
#define main main_limB
#include "../three/limB.cpp"
#undef main
struct Lt{ Lay l; int nb,bi; vector<bool> low; }; static vector<Lt> LT; static D SK=0.0;
static D evg(const Lay&l,int nb,int bi,const int*zs,const int*op,D sz[5][2],D cut){ D best=1; for(int e=0;e<nb-1;e++){ int a=zs[e],b=1-a; D lo[2],hi[2]; bool pt[2]; for(int q=0;q<2;q++){ int j=e+q,sd=q?b:a; D P=sz[j][sd],vl,vh; bool p=false; if(j==0||j==nb-1){vl=0;vh=P;} else if(j==bi){vl=vh=0;p=true;} else { int o=op[j]; bool fl=o<2,top=o&1; D m=(sz[j][0]+sz[j][1])*MU; if(fl==(q==1)){p=true;vl=vh=top?P:0;} else if(top){vl=0;vh=P-m;} else {vl=m;vh=P;} if(!p) best=min(best,(vh-vl)/2); }
   if((q==0)==l.lowL[e]){ D x=P-vh; vh=P-vl; vl=x; } D off=0; if(q==0){ for(int r=l.L[e];r<e;r++) if(l.lowL[e]?l.h[r]>l.h[e]:l.h[r]<l.h[e]) off+=sz[r][a]; } else for(int r=e+2;r<=l.Rr[e];r++) if(l.lowL[e]?l.h[r]<l.h[e+1]:l.h[r]>l.h[e+1]) off+=sz[r][b]; lo[q]=vl+off;hi[q]=vh+off;pt[q]=p; }
  if(pt[0]&&pt[1]){ if(fabs(lo[0]-lo[1])>1e-9) return -1; } else if(pt[0]||pt[1]){ int q=pt[0]?0:1,f=1-q; if(lo[f]>1e-12) best=min(best,lo[q]-lo[f]); if(lo[q]>1e-12) best=min(best,hi[f]-lo[q]); } else best=min(best,iv(lo[0],hi[0],lo[1],hi[1])); if(best<cut) return best; } return best; }
static D roomN(const Inst&I){ static const bool off=getenv("NON")!=nullptr; if(off) return -1; D x=I.xv,xr=I.C.R(x),xo=x-xr,R=I.Rt,O=1-R,yr=R-xr,yo=O-xo,t=I.t; D b=-1; b=max(b,min(t-xr,xr+min(xo,yr)-t)); b=max(b,min(t-(yr-xo),yr-t)); b=max(b,min(t-yr,yr+min(yo,xr)-t)); b=max(b,min(t-(xr-yo),xr-t)); return b; }
struct Bst{D r;string how;};
static Bst roomD(const Inst&I,int G){ Bst B{roomN(I),"N"}; const Curve&C=I.C; D xr=C.R(I.xv),R=I.Rt; for(const Lt&T:LT){ const Lay&l=T.l; int nb=T.nb,bi=T.bi,k=nb-3; // cut e between piece e and e+1. fixed: cuts bi-1 and bi are both xv
   vector<int> fr; for(int e=0;e<nb-1;e++) if(e!=bi-1&&e!=bi) fr.push_back(e); int ng=k<=1?1:G; if(k==0){ D s=0; if(T.low[0])s+=xr; if(T.low[2])s+=R-xr; if(fabs(s-I.t)>1e-9) continue; }
   for(int sc=0;sc<max(1,k);sc++){ // which cut is solved for
     if(k){ int e=fr[sc]; if(T.low[e]==T.low[e+1]) continue; if(k==2&&sc==0){ int e2=fr[1]; if(T.low[e2]!=T.low[e2+1]) continue; } }
     for(int g=0;g<ng;g++){ D c[6]; c[bi-1]=c[bi]=I.xv; if(k==2){ int e=fr[1-sc]; D u=(g+.5)/ng; c[e]=e<bi-1?u*I.xv:I.xv+u*(1-I.xv); }
      if(k){ int e=fr[sc]; D s=0; for(int j=0;j<nb;j++) if(T.low[j]){ if(j!=e) s+=(j==nb-1?R:C.R(c[j])); if(j&&j-1!=e) s-=C.R(c[j-1]); } D y=T.low[e]?I.t-s:s-I.t; if(y<=0||y>=R) continue; c[e]=C.inv(y); }
      bool ok=true; for(int e=1;e<nb-1;e++) if(c[e]<c[e-1]+((e==bi)?0:1e-3)) ok=false; if(!ok||c[0]<1e-3||c[nb-2]>1-1e-3) continue; D sz[5][2]; for(int j=0;j<nb;j++){ D a=j?c[j-1]:0,b=j==nb-1?1:c[j]; sz[j][0]=j==bi?0:C.R(b)-C.R(a); sz[j][1]=j==bi?0:b-a-sz[j][0]; }
      int om=1; for(int i=0;i<k;i++) om*=4; for(int z=0;z<(1<<(nb-1));z++) for(int o=0;o<om;o++){ int zs[4]={z&1,z>>1&1,z>>2&1,z>>3&1},op[5]={0,0,0,0,0}; int oo=o; for(int j=1;j<nb-1;j++) if(j!=bi){op[j]=oo&3;oo>>=2;} D v=evg(l,nb,bi,zs,op,sz,B.r); if(v>B.r){ B.r=v; string nm="bi"+to_string(bi)+" "; for(int j=0;j<nb;j++)nm+=char('0'+l.h[j]); nm+=" z="; for(int j=0;j<nb-1;j++)nm+=zs[j]?'O':'R'; B.how=nm; if(v>.03) return B; } } } } } return B; }
static bool mk(Inst&I,const vector<D>&b,const vector<D>&sl,D x,D tf){ I.C.m={0};I.C.r={0}; for(size_t i=0;i<sl.size();i++){ D e=i<b.size()?b[i]:1; if(e<=I.C.m.back()+1e-6) return false; I.C.r.push_back(I.C.r.back()+(e-I.C.m.back())*sl[i]); I.C.m.push_back(e);} I.Rt=I.C.r.back(); I.t=I.Rt/2*tf; I.xv=x; D xr=I.C.R(x),yl=1-x; D g=SK; // skip neighbourhoods of the exact edges of N, and t near 0
  if(x<g||x>1-g||I.t<(getenv("TM")?atof(getenv("TM")):g)||fabs(x-I.t)<g||fabs(yl-I.t)<g||fabs(I.t-xr)<g||fabs(I.t-(I.Rt-xr))<g||fabs(I.t-(I.Rt-x))<g||fabs(I.t-(I.Rt-yl))<g) return false; return true; }
#ifndef NOMAIN
int main(int ac,char**av){ MU=getenv("MU")?atof(getenv("MU")):.26; D secs=atof(av[1]); int seed=atoi(av[2]); SK=atof(av[3]); int G=24; for(int nb=3;nb<=5;nb++){ int p[6]; iota(p,p+nb,0); do{ Lay l; l.k=nb-2; copy(p,p+nb,l.h); if(sepm(p,0,nb-1,l)) for(int bi=1;bi<nb-1;bi++){ Lt T{l,nb,bi,{}}; for(int j=0;j<nb;j++) T.low.push_back(p[j]<p[bi]); LT.push_back(T);} }while(next_permutation(p,p+nb)); }
 D t0=omp_get_wtime(); struct E{D r;string s;}; vector<E> out; map<string,int> H;
 #pragma omp parallel
 { mt19937_64 g(seed*1000+omp_get_thread_num()); uniform_real_distribution<D> U(0,1); normal_distribution<D> N(0,1); while(omp_get_wtime()-t0<secs){ int ns=2+g()%3; vector<D> b(ns-1),sl(ns); D x,tf; Inst I; do{ for(auto&q:b)q=U(g); sort(b.begin(),b.end()); D a[3]={1/3.,.5,2/3.}; for(auto&q:sl)q=g()%3?a[g()%3]:1/3.+U(g)/3; x=U(g)*.6; tf=g()%3?U(g):1; }while(!mk(I,b,sl,x,tf)); Bst B=roomD(I,G); if(B.r>=.03){ for(int k=0;k<0;k++); }
   for(int s=0;s<60&&omp_get_wtime()-t0<secs;s++){ auto b2=b;auto s2=sl;D x2=x,t2=tf,sc=.15*pow(.02,U(g)); int w=g()%4; if(w==0)b2[g()%b2.size()]+=sc*N(g); else if(w==1){D&q=s2[g()%ns];q=min(2/3.,max(1/3.,q+1.5*sc*N(g)));} else if(w==2)x2+=sc*N(g); else t2=min(1.,t2+sc*N(g)); Inst J; if(x2<=0||x2>=1||t2<=0||!mk(J,b2,s2,x2,t2)) continue; Bst q=roomD(J,G); if(q.r<=B.r){B=q;b=b2;sl=s2;x=x2;tf=t2;I=J;} } if(B.r<.03) B=roomD(I,200);
   #pragma omp critical
   { char u[400]; int p=sprintf(u,"x %.3f xR %.3f t %.3f R %.3f curve",I.xv,I.C.R(I.xv),I.t,I.Rt); for(size_t i=1;i<I.C.m.size();i++) p+=sprintf(u+p," %.3f %.3f",I.C.m[i],(I.C.r[i]-I.C.r[i-1])/(I.C.m[i]-I.C.m[i-1])); out.push_back({B.r,string(u)+" | "+B.how}); H[B.how.substr(0,9)]++; } } }
 sort(out.begin(),out.end(),[](auto&a,auto&b){return a.r<b.r;}); sort(out.begin(),out.end(),[](auto&a,auto&b){return a.r<b.r;}); printf("walks %zu\n",out.size()); for(size_t i=0;i<out.size()&&i<10;i++) printf(" %.4f %s\n",out[i].r,out[i].s.c_str()); }
#endif
