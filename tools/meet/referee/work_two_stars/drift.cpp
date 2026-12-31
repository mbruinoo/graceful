// Referee's own simulation of sections 3-5 of TWO_STARS.md with the EXACT weights h/A and k/(A B) of section 4.
// Rest = many pieces of g nodes, each hanging on a cut node in the middle; half of them join two cut nodes. Conditioned on G by redrawing.
// Reports, at several times, mean of 1[avail]/A_i over number bins and 1[avail]/B_i over length bins (all should be 1).
#include <bits/stdc++.h>
using namespace std; typedef long long ll; mt19937_64 R; double U(){return (R()>>11)*0x1p-53;} ll ri(ll a,ll b){return a+R()%(b-a+1);}
int main(int c,char**v){ ll M=atoll(v[1])/2*2; double wf=atof(v[2]),et=atof(v[3]),mf=atof(v[4]),be=atof(v[5]); int g=atoi(v[6]); bool path=atoi(v[7]); R.seed(atoi(v[8])); bool noA=c>9; 
 ll w=wf*M,z0=et*w; auto b=[&](ll l){ll z=M-l;return z<=z0?0.:min(1.,(double)z/w);};
 vector<double> h(M+1,0); double np=0; for(ll x=0;x<=M;x++){ll t=min(x,M-x); ll lo=t-w+1+M-2*t,hi=min(M,M-t+w-1); hi=min(hi,M-z0-1+t); h[x]=(hi-lo+1-(2*t>=lo-0&&0))/2./w; if(h[x]>1)h[x]=1; np+=h[x];}
 double m=mf*M,xi=(m+be*M)/np; if(xi>=1)return puts("dense"),1;
 vector<char> N(M+1,0),L(M+1,0); vector<double> a(M+1); N[M/2]=L[M/2]=1;
 for(ll y=1;y<M/2;y++){double cc=1-b(M-y);a[y]=a[M-y]=xi*(1-cc/2); if(U()>=xi)continue; N[y]=N[M-y]=L[y]=L[M-y]=1; if(U()<cc){L[M-y]=0;N[U()<.5?y:M-y]=0;}} a[M/2]=xi;a[0]=a[M]=1;
 ll done=0,redraw=0; double s=xi; auto A=[&](ll x){return noA?1.:a[x]-done*h[x]/np;}; auto B=[&](ll l){return noA?1.:b(l)*s;};
 auto rep=[&](){ printf("placed %.3f s=%.4f |",done/m,s); double e[6]={0,z0/(double)w,.3,.6,1,1e18}; vector<double> S(12,0),C(12,0);
  for(ll x=1;x<M;x++){double t=min(x,M-x)/(double)w; int k=0;while(t>=e[k+1])k++; if(N[x])S[k]+=1/(a[x]-done*h[x]/np);C[k]++; if(M-x>z0){double z=(M-x)/(double)w;k=0;while(z>=e[k+1])k++; if(L[x])S[6+k]+=1/(b(x)*s);C[6+k]++;}}
  for(int k=0;k<5;k++)printf(" %.3f",S[k]/C[k]); printf(" | "); for(int k=7;k<11;k++)printf(" %.3f",S[k]/C[k]); 
  double lo=9,hi=0,plo=9,phi=0; for(int q=0;q<400;q++){ll x=q<200?ri(1,2*w):ri(1,M-1); double f[2]={0,0}; for(ll y=max<ll>(0,M-x-w+1);y<=min(M,M-x+w-1);y++) if(y!=x&&y>0&&y<M&&N[y]&&M-abs(x-y)>z0&&L[abs(x-y)]) f[y&1]+=1/(a[y]-done*h[y]/np)/(b(abs(x-y))*s)/w; double F=(f[0]+f[1])/2/h[x];lo=min(lo,F);hi=max(hi,F); double p=f[0]/(f[0]+f[1]);plo=min(plo,p);phi=max(phi,p);} printf(" | F/2h %.3f..%.3f even share %.2f..%.2f\n",lo,hi,plo,phi); };
 vector<ll> S; while(S.size()<200){ll y=ri(M/4,3*M/4);if(N[y]){N[y]=0;S.push_back(y);}}
 int next=0; ll T=m/g; for(ll i=0;i<T;i++){ if(i>=next*T/8){rep();next++;} ll G=S[ri(0,199)],G2=S[ri(0,199)]; bool two=i%2&&G2!=G; 
  double Am=noA?1:1e9; if(!noA){for(ll t=1;t<=w;t+=max<ll>(1,w/200))Am=min(Am,min(A(t),A(M-t)));Am=min(Am,A(z0+1))*.8;}
  vector<ll> p(g),used; bool ok=false; while(!ok){ ok=true; used.clear(); set<ll> n_,l_; for(int j=0;j<g&&ok;j++){ bool last=two&&j==g-1; ll x=j?p[path?j-1:ri(0,j-1)]:-1; 
     double bl=noA?1:(z0/(double)w)*s; ll t=x<0?0:min(x,M-x); if(!noA&&x>=0&&2*t-w>0)bl=min(1.,max((double)z0,(double)(2*t-w))/w)*s;
     for(ll tr=0;;tr++){ if(tr>200000000){puts("stuck");return 1;} ll y=x<0?ri(1,M-1):ri(max<ll>(1,M-x-w+1),min(M-1,M-x+w-1)); if(!N[y])continue; double q=Am/A(y); if(x<0)q*=h[y]; else {ll l=abs(x-y); if(!l||M-l<=z0||!L[l])continue; q*=bl/B(l);} 
       if(j==0){ll l=abs(y-G);if(!l||!L[l])continue; } if(last){ll l=abs(y-G2);if(!l||!L[l])continue;} if(q>1.0001){printf("bound %g\n",q);return 1;} if(U()<q){p[j]=y;break;} }
     auto ul=[&](ll l){if(!l_.insert(l).second)ok=false;}; if(!n_.insert(p[j]).second)ok=false; if(x>=0)ul(abs(x-p[j])); if(j==0)ul(abs(p[j]-G)); if(last)ul(abs(p[j]-G2)); }
   if(!ok)redraw++; else {for(ll y:n_)N[y]=0;for(ll l:l_)L[l]=0;} }
  done+=g; s=xi-done/np; }
 rep(); printf("pieces %lld redrawn %lld\n",T,redraw); }
