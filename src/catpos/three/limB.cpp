// Limit problem for the shape X | B | M2 | M3 | Y, B of size 0 (exact block round v). One free cut. Room as in rooms.cpp.
#include "rooms.cpp"
struct S0{ Lay l; int s1,s2,s3; int o2,o3; }; // s1 = side of B's right end's partner chain: z side at cut B|M2, M2|M3, M3|Y
static vector<Lay> L5,L4; static D XC=1;
static D iv(D a,D b,D c,D d){ return (min(b,d)-max(a,c))/2; }
// blocks: 0 X,1 B,2 M2,3 M3,4 Y ; k=2 or 3 long+1
static D ev(const Lay&l,int nb,const int*zs,const int*op,D sz[5][2]){ D best=1; for(int e=0;e<nb-1;e++){ int a=zs[e],b=1-a; D lo[2],hi[2]; bool pt[2]; for(int q=0;q<2;q++){ int j=e+q,sd=q?b:a; D P=sz[j][sd],vl,vh; bool p=false; if(j==0||j==nb-1){vl=0;vh=P;} else if(j==1){vl=vh=0;p=true;} else { int o=op[j]; bool fl=o<2,top=o&1; D m=(sz[j][0]+sz[j][1])*MU; if(fl==(q==1)){p=true;vl=vh=top?P:0;} else if(top){vl=0;vh=P-m;} else {vl=m;vh=P;} if(!p) best=min(best,(vh-vl)/2); }
   if((q==0)==l.lowL[e]){ D x=P-vh; vh=P-vl; vl=x; } D off=0; if(q==0){ for(int r=l.L[e];r<e;r++) if(l.lowL[e]?l.h[r]>l.h[e]:l.h[r]<l.h[e]) off+=sz[r][a]; } else for(int r=e+2;r<=l.Rr[e];r++) if(l.lowL[e]?l.h[r]<l.h[e+1]:l.h[r]>l.h[e+1]) off+=sz[r][b]; lo[q]=vl+off;hi[q]=vh+off;pt[q]=p; }
  if(pt[0]&&pt[1]){ if(fabs(lo[0]-lo[1])>1e-9) return -1; } else if(pt[0]||pt[1]){ int q=pt[0]?0:1,f=1-q; if(lo[f]>1e-12) best=min(best,lo[q]-lo[f]); if(lo[q]>1e-12) best=min(best,hi[f]-lo[q]); } else best=min(best,iv(lo[0],hi[0],lo[1],hi[1])); if(best<-0.2) return best; } return best; }
struct Best{ D r=-1; string how; };
static Best roomB(const Inst&I,int G,const set<string>*only=nullptr){ Best B; const Curve&C=I.C; D xr=C.R(I.xv); for(int nb:{4,5}) for(const Lay&l:(nb==4?L4:L5)){ bool lw[5]; for(int j=0;j<nb;j++) lw[j]=l.h[j]<l.h[1]; int zmax=1<<(nb-1);
   int ng=nb==4?1:G; for(int g=0;g<ng;g++){ D c[4]; c[0]=I.xv; // cuts: c0 (X|M2), c1 (M2|M3 or M2|Y), c2
     auto fill=[&](D sz[5][2]){ D m[5]={c[0],0,c[1]-c[0],nb==5?c[2]-c[1]:1-c[1],nb==5?1-c[2]:0}; D rr[4]={xr,C.R(c[1]),nb==5?C.R(c[2]):I.Rt,I.Rt}; D r[5]={rr[0],0,rr[1]-rr[0],rr[2]-rr[1],nb==5?rr[3]-rr[2]:0}; for(int j=0;j<nb;j++){sz[j][0]=r[j];sz[j][1]=m[j]-r[j];} };
     if(nb==4){ D y; D b=lw[0]?xr:0; if(lw[2]&&!lw[3]) y=xr+I.t-b; else if(!lw[2]&&lw[3]) y=I.Rt-(I.t-b); else continue; if(y<=xr||y>=I.Rt) continue; c[1]=C.inv(y); }
     else { D b=lw[0]?xr:0; bool A=lw[2],E=lw[3],F=lw[4]; if(A==E&&E==F) continue; D f=(g+0.5)/ng*(1-I.xv)+I.xv; D T=I.t-b; // solve one cut
       if(A==E){ c[1]=f; D y=A?xr+T:I.Rt-T; if(y<=xr||y>=I.Rt) continue; c[2]=C.inv(y); }
       else if(E==F){ c[2]=f; D y=A?xr+T:I.Rt-T; if(y<=xr||y>=I.Rt) continue; c[1]=C.inv(y); }
       else { c[1]=f; D r1=C.R(f); D y=E?r1+T:(r1-xr)+I.Rt-T; if(!E) y=I.Rt-(T-(r1-xr)); if(y<=r1||y>=I.Rt) continue; c[2]=C.inv(y); } }
     if(c[1]<=I.xv+1e-3||(nb==5&&c[2]<=c[1]+1e-3)||c[nb-3]>=1-1e-3) continue; D sz[5][2]; fill(sz);
     for(int z=0;z<zmax;z++) for(int o=0;o<(nb==5?16:4);o++){ int zs[4]={z&1,z>>1&1,z>>2&1,z>>3&1},op[5]={0,0,o&3,o>>2&3,0}; D v=ev(l,nb,zs,op,sz); if(v>B.r){ string nm="order "; for(int j=0;j<nb;j++) nm+=char('0'+l.h[j]); nm+=" z="; for(int j=0;j<nb-1;j++) nm+=zs[j]?'O':'R'; const char*on[4]={"L0","Lt","R0","Rt"}; for(int j=2;j<nb-1;j++) nm+=string(" ")+on[op[j]]; if(only&&!only->count(nm)) continue; B.r=v; B.how=nm; } } } } return B; }
int main(int ac,char**av){ if(getenv("MU"))MU=atof(getenv("MU")); for(int nb:{4,5}){ int p[6]; iota(p,p+nb,0); do{ Lay l; l.k=nb-2; copy(p,p+nb,l.h); if(sepm(p,0,nb-1,l)) (nb==4?L4:L5).push_back(l);}while(next_permutation(p,p+nb)); } D secs=atof(av[1]); if(getenv("XC")) XC=atof(getenv("XC")); int seed=atoi(av[2]),G=64; D t0=omp_get_wtime(); vector<pair<D,string>> E; map<string,int> H;
 #pragma omp parallel
 for(long it=omp_get_thread_num();omp_get_wtime()-t0<secs;it+=omp_get_num_threads()){ mt19937_64 g(seed*7919ull+it); uniform_real_distribution<D> U(0,1); normal_distribution<D> N(0,1); int ns=2+g()%3; vector<D> b(ns-1),sl(ns); D xf,tf; Inst I; do{ for(auto&x:b)x=U(g); sort(b.begin(),b.end()); D a[3]={1/3.,.5,2/3.}; for(auto&x:sl)x=g()%3?a[g()%3]:1/3.+U(g)/3; xf=XC*U(g); tf=g()%2?1:.5+U(g)/2; }while(!build(I,b,sl,xf,tf)); Best B=roomB(I,G); for(int s=0;s<120&&omp_get_wtime()-t0<secs;s++){ auto b2=b;auto s2=sl;D x2=xf,t2=tf,sc=.1*pow(.02,U(g)); int w=g()%4; if(w==0)b2[g()%b2.size()]+=sc*N(g); else if(w==1){D&q=s2[g()%ns];q=min(2/3.,max(1/3.,q+1.5*sc*N(g)));} else if(w==2)x2=min(1.,x2+3*sc*N(g)); else t2=min(1.,t2+sc*N(g)); Inst J; x2=min(x2,XC); if(x2<=0||!build(J,b2,s2,x2,t2)) continue; Best q=roomB(J,G); if(q.r<=B.r){B=q;b=b2;sl=s2;xf=x2;tf=t2;I=J;} } B=roomB(I,1000);
  #pragma omp critical
  { char u[300]; int p=sprintf(u,"x/t %.3f t/R %.3f R %.3f curve",I.xv/I.t,I.t/I.Rt,I.Rt); for(size_t i=1;i<I.C.m.size();i++) p+=sprintf(u+p," %.3f %.3f",I.C.m[i],(I.C.r[i]-I.C.r[i-1])/(I.C.m[i]-I.C.m[i-1])); E.push_back({B.r,string(u)+" | "+B.how}); H[B.how]++; } }
 sort(E.begin(),E.end()); printf("MU %.4f walks %zu\n",MU,E.size()); for(size_t i=0;i<E.size()&&i<6;i++) printf("  %.4f %s\n",E[i].first,E[i].second.c_str()); }
