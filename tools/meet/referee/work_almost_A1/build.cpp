// referee A1: builds the law of ALMOST_ALL.md 2.3-2.4 as real numbers for one N, U=3^(K-1), and tests (L1),(L2),(L3).
// usage: build tab.txt K N eta mode    mode 0 = as written (table's far law up to the middle); 1 = blended into a law of x+y-N only
#include <bits/stdc++.h>
using namespace std; typedef double D; typedef long long ll;
D psi_[3][200],nearT[2][3][140][140],farT[2][3][101]; int U,N,mode;D lam,rho;
vector<char> fr,lenfree; vector<D> phi,Hh,Ww,fac;
inline bool pr(int x,int yp,D*o){ // the three parts (I,1,2) of Psi*U, before normalising; x<N-yp, both free
  int z=x+yp; if(!lenfree[N-z])return false; if(yp==6){if(x<45*U||x>=47*U)return false;o[0]=1-lam;o[1]=o[2]=lam/2;return true;} // the one free number N-6 below high cell 21: a row given by hand (referee's repair)
  D k=z<39*U?2:1;
  if(x<11*U){int s=z/U;if(s>=107)return false;for(int q=0;q<3;q++)o[q]=k*psi_[q][s];return o[0]+o[1]+o[2]>0;}
  int i=x/U,j=yp/U,t=(x%U+yp%U)>=U;
  if(i+j<120){ if(abs(i-j)>50)return false;for(int q=0;q<3;q++)o[q]=k*nearT[t][q][i][j];return true;}
  D F=0,f=phi[z],T[3]={0,0,0}; if(abs(i-j)<=50)for(int q=0;q<3;q++)F+=T[q]=farT[t][q][i-j+50];
  D sh[3]={1-lam,lam/2,lam/2};
  if(mode==0){if(F==0)return false;for(int q=0;q<3;q++)o[q]=f*T[q]+(1-f)*sh[q]*F;}
  else{D g=abs(x-yp)<50*U?0.02:0;for(int q=0;q<3;q++)o[q]=f*T[q]+(1-f)*sh[q]*g;}
  return true;}
template<class Fn> void pairs(Fn fn){auto yy=[&](int x,int yp){if(fr[N-yp]){D o[3];if(pr(x,yp,o))fn(x,yp,o);}}; // all pairs x<y in the band
  for(int x=0;x<=N;x++)if(fr[x]){int lo=x<11*U?21*U:max(21*U,(x/U-51)*U),hi=x<11*U?107*U-x:(x/U+52)*U;hi=min(hi,N-x-1);
    if(x>=45*U&&x<47*U)yy(x,6);for(int yp=lo;yp<=hi;yp++)yy(x,yp);}}
int main(int c_,char**v){FILE*f=fopen(v[1],"r");int a,k,b,c,d;D e;while(fscanf(f,"%d%d%d%d%d%lf",&a,&k,&b,&c,&d,&e)==6){e/=3e6;if(a==0)psi_[k][c]=e;if(a==1)nearT[b][k][c][d]=e;if(a==2)farT[b][k][c+50]=e;}
 int K=atoi(v[2]);N=atoi(v[3]);D eta=atof(v[4]);mode=atoi(v[5]);U=1;for(int i=1;i<K;i++)U*=3;int n=N+1;
 fr.assign(n,1);lenfree.assign(N+1,1);lenfree[0]=0;vector<int>sl,sh,pl,ph;auto use=[&](int x){assert(x>=0&&x<=N&&fr[x]);fr[x]=0;};auto ul=[&](int x,int y){int l=abs(x-y);assert(lenfree[l]);lenfree[l]=0;};
 use(0);use(N);ul(0,N);for(int j=1;j<=5;j++)use(N-j),ul(0,N-j);for(int j=6;j<=11;j++)use(j),ul(j,N);
 for(int q=1;q<=U;q*=3)for(int r=0;r<q;r++){int s=4*q+r;use(s);sl.push_back(s);for(int t=8;t<20;t++)use(N-t*q-r),ul(s,N-t*q-r);s=N-7*q-r;use(s);sh.push_back(s);for(int t=17;t<=30;t++)if(t<28||t==30)use(t*q+r),ul(s,t*q+r);use(15*q+r);use(N-20*q-r);pl.push_back(15*q+r);ph.push_back(N-20*q-r);ul(15*q+r,N-20*q-r);}
 ll nf=0,lf=0,thin=0;for(int x=0;x<n;x++)nf+=fr[x];for(int l=1;l<=N;l++)lf+=lenfree[l];for(int x=0;x<11*U;x++)thin+=fr[x];
 bool ok=1;for(int l=N-36*U+1;l<=N;l++)ok&=!lenfree[l];for(int z=36*U;z<N;z++)ok&=lenfree[N-z]==(z>=39*U||(z-36*U)%2==0);ok&=fr[N-6];for(int j=7;j<21*U;j++)ok&=!fr[N-j];for(int x=0;x<=N-21*U;x++)if(x>=11*U){int i=x/U;bool w=!(i==15||(i>=17&&i<=27)||i==30);ok&=(fr[x]==w);}
 ll odd=0;for(int x=1;x<11*U;x+=2)odd+=fr[x];
 int h=2*sl.size()+pl.size();ll mL=(nf+2)/3,m=nf-mL;lam=(D)mL/nf;rho=(D)mL/m;
 printf("K %d U %d N %d N/U %.1f eta %g mode %d | front as described: %s; thin %lld = 3U+%lld (odd %lld); hooks %d = 4.5U%+.1f; free lengths %lld = h+m+mL %s\n",K,U,N,(D)N/U,eta,mode,ok?"yes":"NO",thin,thin-3*U,odd,h,h-4.5*U,lf,lf==h+m+mL?"yes":"NO");
 // W
 int wl=int(.52*N);Ww.assign(N+1,0);vector<D>wx(n,0);{vector<int>used,p(n+1,0);for(int x=0;x<n;x++){p[x+1]=p[x]+fr[x];if(!fr[x])used.push_back(x);}
  for(int l=1;l<=wl;l++){ll cnt=N+1-l;for(int u:used){if(u+l<=N)cnt--;if(u-l>=0)cnt--;if(u+l<=N&&!fr[u+l])cnt++;}Ww[l]=2*cnt*eta/n;assert(lenfree[l]);}
  for(int x=0;x<n;x++)if(fr[x])wx[x]=eta/n*(p[min(N,x+wl)+1]-p[max(0,x-wl)]-1);}
 vector<D>cc(n,0),q(n),Dd(n);for(int x=0;x<n;x++)if(fr[x])cc[x]=(D)m/nf;Hh.assign(N+1,0);phi.assign(N+1,1);fac.assign(N+1,1);vector<D>den;D ch=1;int it=0;
 for(;it<60&&ch>1e-13;it++){D A=0,B=0;for(int x=0;x<n;x++){if(x<=.49*N)A+=cc[x];else if(x<.51*N)B+=cc[x];}D qm=(m/2.-A)/B;if(qm<0||qm>1){printf("q out of range %g\n",qm);}
  for(int x=0;x<n;x++)q[x]=x<=.49*N?1:x<.51*N?qm:0;
  fill(Hh.begin(),Hh.end(),0);auto add=[&](vector<int>&P,bool low,D w){for(int e:P)for(int x=0;x<n;x++)if(fr[x])Hh[abs(x-e)]+=w*cc[x]*(low?q[x]:1-q[x]);};
  add(sl,1,2./m);add(sh,0,2./m);add(pl,1,1./m);add(ph,0,1./m); // h_star/m/#low places=2/m; pairs 1/m
  D s=0;for(int l=1;l<=N;l++){if(!lenfree[l]&&Hh[l]>0){printf("hook edge on used length %d %g\n",l,Hh[l]);return 1;}}
  for(int l=N;l>=1;l--){s+=Hh[l];phi[N-l]=1-s/h;}phi[N]=0; if(it==0)printf("hook edges total %.6f (h=%d)\n",s,h);
  den.assign(N+1,0);pairs([&](int x,int yp,D*o){den[x+yp]+=o[0]+o[1]+o[2];});
  for(int l=1;l<=N;l++)if(lenfree[l]){D dn=den[N-l]; if(dn<=0){printf("empty place %d\n",N-l);dn=1;} fac[N-l]=(1-Hh[l]-Ww[l])/dn;}
  Dd.assign(n,0);pairs([&](int x,int yp,D*o){D w=(o[0]+o[1]+o[2])*fac[x+yp];Dd[x]+=w;Dd[N-yp]+=w;});
  ch=0;for(int x=0;x<n;x++)if(fr[x]){D nc=(Dd[x]+2*wx[x]-1)/(1+rho);ch=max(ch,fabs(nc-cc[x]));cc[x]=nc;}}
 D sc=0,mn=9,mx=0,mb=0,mm=0,Hm=0,dd=0;for(int x=0;x<n;x++)if(fr[x]){sc+=cc[x];mn=min(mn,cc[x]);mx=max(mx,cc[x]);int t=min(x,N-x);if(t>120*U){(t>N/2-60*U?mm:mb)=max(t>N/2-60*U?mm:mb,fabs(cc[x]-2/3.));}}
 for(D w:Hh)Hm=max(Hm,w);for(int z=39*U;z<N-1;z++)dd=max(dd,fabs(den[z]/U-1));
 printf("fixed point after %d rounds; sum c - m = %.1e; c in [%.4f,%.4f]; |c-2/3| bulk %.4f, middle %.4f; max H %.4f; |places-1| %.1e\n",it,sc-m,mn,mx,mb,mm,Hm,dd);
 // residuals of the first splitting
 vector<D>a_(n),b_(n);for(int x=0;x<n;x++)if(fr[x])a_[x]=rho*cc[x]-wx[x],b_[x]=1-cc[x]-wx[x];
 pairs([&](int x,int yp,D*o){D g=fac[x+yp];int y=N-yp;a_[x]-=o[1]*g;b_[y]-=o[1]*g;a_[y]-=o[2]*g;b_[x]-=o[2]*g;});
 D r[3]={0,0,0},fx[3]={0,0,0};D c1=0,c2=0;
 for(int t=0;t<=N/2;t++){int R=t<120*U?0:t<N/2-60*U?1:2;D a=a_[t],b=b_[N-t],a2=a_[N-t],b2=b_[t];r[R]=max({r[R],fabs(a),fabs(b),fabs(a2),fabs(b2)});c1+=a-b;c2+=a2-b2;if(t%U==U-1)fx[R]=max({fx[R],fabs(c1)/U,fabs(c2)/U});}
 printf("first splitting, residual per number (ends/bulk/middle): %.4f %.4f %.4f; missing flux in units: %.4f %.4f %.4f\n",r[0],r[1],r[2],fx[0],fx[1],fx[2]);
 // repair: least change A[parent]+B[leaf] on partner pairs, conjugate gradients
 vector<D>p1(n+1),p2(n+1);
 auto rngx=[&](int x,int&lo,int&hi){ // y' range of partners of x in the low role, x<y
   if(x<11*U){lo=max(21*U,50*U-x);hi=81*U-x-1;}else{int i=x/U;lo=max(21,max(i-35,39-i))*U;hi=(i+36)*U-1;}hi=min(hi,N-x-1);};
 auto rngy=[&](int yp,int&lo,int&hi,int&l2,int&h2){int j=yp/U;lo=max(11,max(j-35,39-j))*U;hi=min((j+36)*U-1,N-yp-1);l2=max(0,50*U-yp);h2=min(11*U-1,81*U-yp-1);};
 auto mul=[&](const vector<D>&X,vector<D>&Y){ // X = (A,B) ; degrees and sums over free
   vector<D>PA(n+1,0),PB(n+1,0),PF(n+1,0);for(int x=0;x<n;x++)PA[x+1]=PA[x]+(fr[x]?X[x]:0),PB[x+1]=PB[x]+(fr[x]?X[n+x]:0),PF[x+1]=PF[x]+fr[x];
   Y.assign(2*n,0);auto g=[&](int x,int lo,int hi){if(lo>hi)return;D c=PF[hi+1]-PF[lo];Y[x]+=c*X[x]+PB[hi+1]-PB[lo];Y[n+x]+=c*X[n+x]+PA[hi+1]-PA[lo];};
   for(int x=0;x<n;x++)if(fr[x]){int lo,hi,l2,h2;if(x<N-21*U){rngx(x,lo,hi);g(x,N-hi,N-lo);}int yp=N-x;if(yp==6)g(x,45*U,47*U-1);if(x>=45*U&&x<47*U)g(x,N-6,N-6);if(yp>=21*U&&x>=11*U){rngy(yp,lo,hi,l2,h2);g(x,lo,hi);g(x,l2,h2);}}};
 vector<D>X(2*n,0),R0(2*n),P,AP;for(int x=0;x<n;x++)R0[x]=a_[x],R0[n+x]=b_[x];P=R0;D rr=0;for(D w:R0)rr+=w*w;D r0=rr;int ci=0;
 for(;ci<40000&&rr>1e-22*n;ci++){mul(P,AP);D pap=0;for(int i=0;i<2*n;i++)pap+=P[i]*AP[i];D al=rr/pap,s=0;for(int i=0;i<2*n;i++){X[i]+=al*P[i];R0[i]-=al*AP[i];s+=R0[i]*R0[i];}D be=s/rr;rr=s;for(int i=0;i<2*n;i++)P[i]=R0[i]+be*P[i];}
 // final law, everything recomputed from the entries
 vector<D>ta(n,0),tb(n,0),tI(n,0),tl(N+1,0);D mi[3][2]={{9,9},{9,9},{9,9}};D big=0;
 auto part=[&](int x,int yp){int z=x+yp;if(yp==6)return true;if(yp<21*U)return false;if(x<11*U)return z>=50*U&&z<81*U;return abs(x/U-yp/U)<=35&&x/U+yp/U>=39;};
 ll cntp=0;pairs([&](int x,int yp,D*o){int y=N-yp;D g=fac[x+yp];D j1=o[1]*g,j2=o[2]*g,F=(o[0]+o[1]+o[2])*g;bool p=part(x,yp);if(p){D u1=X[x]+X[n+y],u2=X[y]+X[n+x];big=max({big,fabs(u1),fabs(u2)});j1+=u1;j2+=u2;cntp++;}D I=F-j1-j2;int t=min(x,yp),R=x+yp<240*U?0:x+yp<N-120*U?1:2;if(p)mi[R][0]=min({mi[R][0],j1,j2}),mi[R][1]=min(mi[R][1],I);
   ta[x]+=j1;tb[y]+=j1;ta[y]+=j2;tb[x]+=j2;tI[x]+=I;tI[y]+=I;tl[N-x-yp]+=j1+j2+I;});
 D e1=0,e2=0,e3=0,e4=0;for(int x=0;x<n;x++)if(fr[x])e1=max(e1,fabs(ta[x]+wx[x]-rho*cc[x])),e2=max(e2,fabs(tb[x]+wx[x]-1+cc[x])),e3=max(e3,fabs(tI[x]-2*cc[x]));
 for(int l=1;l<=N;l++)e4=max(e4,fabs(tl[l]+Hh[l]+Ww[l]-lenfree[l]));
 printf("repair (cg %d): largest change %.5f/U; errors: parents %.1e leaves %.1e inner %.1e lengths %.1e\n",ci,big*U,e1,e2,e3,e4);
 for(int R=0;R<3;R++)printf("  smallest entry x U on partner pairs, %s: leaves %.5f inner %.5f\n",R==0?"ends  ":R==1?"bulk  ":"middle",mi[R][0]*U,mi[R][1]*U);
}
