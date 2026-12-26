// Room of each layout, layout by layout, in the large-n limit. A layout ("signature") is fixed:
// heights of the blocks, where v sits, the side of the left node at every cut, and which end of each Mi is extreme.
// slack(sig, cuts) = least slack of its linear inequalities. Library grows when an instance has poor room.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef double D; static D MU=0.32;
struct Curve{ vector<D> m,r; D R(D x)const{ size_t i=1; while(i+1<m.size()&&m[i]<x) i++; return r[i-1]+(r[i]-r[i-1])*(x-m[i-1])/(m[i]-m[i-1]); }
 D inv(D y)const{ size_t i=1; while(i+1<m.size()&&r[i]<y) i++; return m[i-1]+(m[i]-m[i-1])*(y-r[i-1])/(r[i]-r[i-1]); } };
struct Inst{ Curve C; D xv,t,Rt; };
struct Lay{ int k; int h[6]; int L[6],Rr[6]; bool lowL[6]; };
static bool sepm(const int*h,int a,int b,Lay&l){ if(a==b) return true; for(int i=a;i<b;i++){ int xl=0,nl=99,xr=0,nr=99; for(int j=a;j<=i;j++) xl=max(xl,h[j]),nl=min(nl,h[j]); for(int j=i+1;j<=b;j++) xr=max(xr,h[j]),nr=min(nr,h[j]);
  if(xl<nr||xr<nl){ l.L[i]=a;l.Rr[i]=b;l.lowL[i]=xl<nr; return sepm(h,a,i,l)&&sepm(h,i+1,b,l);} } return false; }
// op of a piece: 0 left end on place 0; 1 left end on top; 2 right end on place 0; 3 right end on top
struct Sig{ Lay l; int vb,vend; int side[5]; int op[6]; int vc,sc; vector<int> gr; bool low[6]; bool vpt; };
static bool prep(Sig&s){ int k=s.l.k; s.vc=s.vend?s.vb:s.vb-1; if(s.side[s.vc]!=(s.vend?0:1)) return false; int o=s.op[s.vb]; s.vpt=(o<2)==(s.vend==0);
 for(int j=0;j<k+2;j++) s.low[j]=s.l.h[j]<s.l.h[s.vb]||(s.vpt&&(o&1)&&j==s.vb);
 s.sc=-1; if(s.vpt){ for(int i=0;i<=k;i++) if(i!=s.vc&&s.low[i]!=s.low[i+1]) s.sc=i; if(s.sc<0) return false; }
 s.gr.clear(); for(int i=0;i<=k;i++) if(i!=s.vc&&i!=s.sc) s.gr.push_back(i);
 // two extreme ends meeting at a cut need equal offsets; allowed only if both are structurally 0
 return true; }
static D slack(const Sig&s,const Inst&I,D*c){ int k=s.l.k,nb=k+2; const Lay&l=s.l; D rc[6]; c[s.vc]=I.xv; for(int i=0;i<=k;i++) if(i!=s.sc){ if(c[i]<=0||c[i]>=1) return -1; rc[i]=I.C.R(c[i]); }
 if(s.sc>=0){ D x=0;int co=0; for(int j=0;j<nb;j++) if(s.low[j]){ if(j<=k){ if(j==s.sc) co++; else x+=rc[j]; } else x+=I.Rt; if(j){ if(j-1==s.sc) co--; else x-=rc[j-1]; } } D y=(I.t-x)*co; if(y<=0||y>=I.Rt) return -1; rc[s.sc]=y; c[s.sc]=I.C.inv(y); }
 for(int i=1;i<=k;i++) if(c[i]<=c[i-1]+1e-3) return -1;
 D sz[6][2]; for(int j=0;j<nb;j++){ D m=(j<=k?c[j]:1)-(j?c[j-1]:0), r=(j<=k?rc[j]:I.Rt)-(j?rc[j-1]:0); sz[j][0]=r; sz[j][1]=m-r; }
 D best=1; auto need=[&](D x){ best=min(best,x); return x>-0.5; };
 for(int i=0;i<=k;i++){ int a=s.side[i],b=1-a; D lo[2],hi[2]; bool pt[2],zl[2]; // measure on each side of the cut
  for(int e=0;e<2;e++){ int j=i+e,sd=e?b:a; D P=sz[j][sd]; D vlo,vhi; bool p=false; if(j==0||j==nb-1){vlo=0;vhi=P;} else { int o=s.op[j]; bool fl=o<2,top=o&1; D m=(sz[j][0]+sz[j][1])*MU; if(fl==(e==1)){ p=true; vlo=vhi=top?P:0; } else if(top){vlo=0;vhi=P-m;} else {vlo=m;vhi=P;} if(!p) need((vhi-vlo)/2); }
   if(i==s.vc&&j==s.vb&&!p){ D w=I.t; for(int q=0;q<nb;q++) if(s.low[q]) w-=sz[q][0]; need(w-vlo);need(vhi-w); vlo=vhi=w;p=true; }
   bool wantdepth=(e==0)==l.lowL[i]; if(wantdepth){ D x=P-vhi; vhi=P-vlo; vlo=x; }
   D off=0; bool any=false; if(e==0){ for(int q=l.L[i];q<i;q++) if(l.lowL[i]? l.h[q]>l.h[i] : l.h[q]<l.h[i]){off+=sz[q][a];any=true;} } else for(int q=i+2;q<=l.Rr[i];q++) if(l.lowL[i]? l.h[q]<l.h[i+1] : l.h[q]>l.h[i+1]){off+=sz[q][b];any=true;}
   lo[e]=vlo+off;hi[e]=vhi+off;pt[e]=p;zl[e]=lo[e]<1e-12; }
  if(pt[0]&&pt[1]){ if(!(zl[0]&&zl[1])) return -1; }
  else if(pt[0]||pt[1]){ int e=pt[0]?0:1,f=1-e; if(!zl[f]) need(lo[e]-lo[f]); if(!(zl[e]&&zl[f])) need(hi[f]-lo[e]); }
  else need((min(hi[0],hi[1])-max(lo[0],lo[1]))/2); 
  if(best<-0.5) return best; }
 return best; }
static D room(const Sig&s,const Inst&I,D*bc,int G0=0){ int f=s.gr.size(); D c[6]={},b=-1; int G=G0?G0:(f==1?48:(f==2?20:10)); D ctr[3],w=0.5; for(int i=0;i<f;i++) ctr[i]=0.5; int lv=G0?1:6;
 for(int z=0;z<lv;z++){ int g=z?7:G; long T=1; for(int i=0;i<f;i++) T*=g; D nc[3]; copy(ctr,ctr+3,nc); for(long it=0;it<T;it++){ long q=it; for(int i=0;i<f;i++){ c[s.gr[i]]=ctr[i]+w*((2*(q%g)+1.0)/g-1); q/=g; } D v=slack(s,I,c); if(v>b){ b=v; copy(c,c+6,bc); for(int i=0;i<f;i++) nc[i]=c[s.gr[i]]; } } if(b<=-0.9) return b; copy(nc,nc+3,ctr); w=z? w*0.4: 1.5/G; }
 return b; }
static string name(const Sig&s){ string o; const char*nm="XABCDY"; vector<pair<int,char>> v; int k=s.l.k; for(int j=0;j<k+2;j++) v.push_back({s.l.h[j],j==0?'X':j==k+1?'Y':char('0'+j)}); sort(v.begin(),v.end()); o="low>high:"; for(auto&p:v)o+=p.second; o+=string(" v=")+(s.vend?"last":"first")+to_string(s.vb)+" zside="; for(int i=0;i<=k;i++)o+=s.side[i]?'O':'R'; o+=" ops="; const char*on[4]={"L0","Lt","R0","Rt"}; for(int j=1;j<=k;j++){o+=on[s.op[j]]; if(j<k)o+=",";} return o; }
static vector<Sig> all[4];
static void enumerate(){ for(int k=1;k<=3;k++){ int p[6]; iota(p,p+k+2,0); do{ Lay l; l.k=k; copy(p,p+k+2,l.h); if(!sepm(p,0,k+1,l)) continue; for(int vb=1;vb<=k;vb++) for(int ve=0;ve<2;ve++) for(int sd=0;sd<(1<<(k+1));sd++) for(int o=0;o<(1<<(2*k));o++){ Sig s; s.l=l;s.vb=vb;s.vend=ve; for(int i=0;i<=k;i++)s.side[i]=sd>>i&1; for(int j=1;j<=k;j++)s.op[j]=o>>(2*(j-1))&3; if(prep(s)) all[k].push_back(s);} }while(next_permutation(p,p+k+2)); } }
static bool valid(const Inst&I){ D K=max(I.Rt,1-I.Rt); return I.t<=I.Rt/2+1e-12&&I.C.R(K)<=I.t+1e-12&&I.xv<=I.t&&I.xv>1e-3; }
static bool build(Inst&I,const vector<D>&b,const vector<D>&sl,D xf,D tf){ I.C.m={0};I.C.r={0}; for(size_t i=0;i<sl.size();i++){ D e=i<b.size()?b[i]:1; if(e<=I.C.m.back()+1e-6) return false; I.C.r.push_back(I.C.r.back()+(e-I.C.m.back())*sl[i]); I.C.m.push_back(e);} I.Rt=I.C.r.back(); I.t=I.Rt/2*tf; I.xv=I.t*xf; return valid(I); }
static void show(const Inst&I){ printf("x=%.4f t=%.4f R=%.4f curve",I.xv,I.t,I.Rt); for(size_t i=1;i<I.C.m.size();i++) printf(" %.4f %.4f",I.C.m[i],(I.C.r[i]-I.C.r[i-1])/(I.C.m[i]-I.C.m[i-1])); }
