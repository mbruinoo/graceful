// Fresh reader: one ordinary stage on real random label sets, from the statements of sections 5.2 and 6 alone.
// The exact law is found by iterated scaling (it converges to a positive law only if the counts and the one slope suffice).
// Then random tree pieces are placed by the free draw (redrawn on a collision). At the end the sums (S1) are averaged over
// 8 blocks of numbers (places) each. usage: stage_fresh s L runs wid control      control=1: V-type error put in on purpose
#include <bits/stdc++.h>
using namespace std; typedef vector<double> vd; typedef vector<int> vi;
mt19937_64 rng(7); double rnd(){return uniform_real_distribution<double>(0,1)(rng);}
int main(int ac,char**av){
 int s=atoi(av[1]),L=atoi(av[2]),runs=atoi(av[3]); double wid=atof(av[4]); const double eps=.05,kap=.5,lam=.4;
 int s2=(int)llround(s*(1+kap)),nz=s2-s; double al=.5-eps,be=(1+kap)*(.5+eps);
 auto ramp=[&](double t){return min(.92,max(.08,.5+.42*(t-.5)/eps));};
 auto U=[&](double t){ if(t<al||t>be) return 0.; if(t<.5+eps) return ramp(t); if(t>(1+kap)*al) return 1-ramp(t/(1+kap)); return 1.;};
 vector<vector<vd>> R(5,vector<vd>(8)); double red=0,worst=0,jmin=1e9,jmax=0; int rounds=0;
 for(int run=0;run<runs;run++){
  vi X[2]; for(int e=0;e<2;e++) for(int x=al*s;x<=be*s;x++) if(rnd()<U((double)x/s)) X[e].push_back(x);
  int nl=llround(lam*nz/2), p=llround((1-lam)*nz/L), tot=nz+p; int want[2]={tot/2,tot-tot/2};
  for(int e=0;e<2;e++){ set<int> S(X[e].begin(),X[e].end()); while((int)S.size()!=want[e]){int x=.47*s+rnd()*.33*s; if((int)S.size()>want[e]) S.erase(x); else S.insert(x);} X[e].assign(S.begin(),S.end()); }
  double m[2]={(double)want[0]-nl,(double)want[1]-nl},M=m[0]+m[1]-p; vd c[2],v[2],ic(nz); double tau,den=0,lhs=0,rho[2],vc[2],mean[2];
  double Zs=0; for(int z=0;z<nz;z++) Zs+=s+z; double zm=Zs/nz,vz=0; for(int z=0;z<nz;z++) vz+=(s+z-zm)*(s+z-zm);
  for(int e=0;e<2;e++){ rho[e]=M/m[e];vc[e]=nl/m[e];double c0=m[e]/X[e].size(); mean[e]=accumulate(X[e].begin(),X[e].end(),0.)/X[e].size();
   for(int x:X[e]){lhs+=((rho[e]+vc[e])*c0+1-c0)*x; den+=(rho[e]+vc[e]-1)*(x-mean[e])*(x-mean[e]);} }
  tau=(Zs-lhs)/den; double sum1=0; for(int e=0;e<2;e++) for(int x:X[e]){double q=m[e]/X[e].size()+tau*(x-mean[e]);c[e].push_back(q);v[e].push_back(vc[e]*q);sum1+=rho[e]*q*x;}
  double tau2=(sum1-M/nz*Zs)/vz; for(int z=0;z<nz;z++) ic[z]=M/nz+tau2*(s+z-zm);
  // pairs, by rows (low) and columns (high)
  int A=X[0].size(),B=X[1].size(); vector<int> st(A+1),cy,cz; for(int a=0;a<A;a++){st[a]=cy.size();for(int b=0;b<B;b++){int z=X[0][a]+X[1][b];auto out=[&](int x){return x<al*s+.2*eps*s||x>be*s-.3*eps*s;}; if(z>=s&&z<s2&&abs(X[0][a]-X[1][b])<=(out(X[0][a])||out(X[1][b])?4.5:wid)*eps*z){cy.push_back(b);cz.push_back(z-s);}}} st[A]=cy.size(); size_t E=cy.size();
  vector<float> J[3]; for(auto&q:J) q.assign(E,1.f);  // 0 inner, 1 parent low, 2 parent high
  auto scale=[&](vector<float>&Q,const vd&r,const vd&co,double&err){ vd C(B); for(int a=0;a<A;a++){double t=0;for(int k=st[a];k<st[a+1];k++)t+=Q[k]; float f=r[a]/t; err=max(err,fabs(f-1.)); for(int k=st[a];k<st[a+1];k++){Q[k]*=f;C[cy[k]]+=Q[k];}} for(int b=0;b<B;b++)C[b]=co[b]/C[b]; for(size_t k=0;k<E;k++)Q[k]*=C[cy[k]]; };
  vd r0,r1; for(double q:c[0])r0.push_back(rho[0]*q); for(double q:c[1])r1.push_back(rho[1]*q); vd l0,l1; for(double q:c[0])l0.push_back(1-q); for(double q:c[1])l1.push_back(1-q);
  int it; double err=1; for(it=0;it<1500&&err>2e-5;it++){ err=0; scale(J[0],r0,r1,err); scale(J[1],v[0],l1,err); scale(J[2],l0,v[1],err); vd p0(nz),p1(nz); for(size_t k=0;k<E;k++){p0[cz[k]]+=J[0][k];p1[cz[k]]+=J[1][k]+J[2][k];} for(int z=0;z<nz;z++){p0[z]=ic[z]/p0[z];p1[z]=(1-ic[z])/p1[z];} for(size_t k=0;k<E;k++){J[0][k]*=p0[cz[k]];J[1][k]*=p1[cz[k]];J[2][k]*=p1[cz[k]];} }
  rounds=max(rounds,it);worst=max(worst,err); for(auto&Q:J) for(float q:Q){jmin=min(jmin,(double)q*s);jmax=max(jmax,(double)q*s);}
  // column lists
  vector<int> sc(B+1),ca(E),ck(E); for(int b:cy) sc[b+1]++; for(int b=0;b<B;b++)sc[b+1]+=sc[b]; {vi w(sc.begin(),sc.end()); for(int a=0;a<A;a++)for(int k=st[a];k<st[a+1];k++){ca[w[cy[k]]]=a;ck[w[cy[k]]++]=k;}}
  // pieces
  struct T{vi par,side,dep,w;}; vector<T> P(p); int tn=m[0]+m[1],cn[2]={0,0}; vector<pair<int,int>> who[2];
  for(int q=0;q<p;q++){ int k=tn/p+(q<tn%p); T&t=P[q]; vi dg; for(int a=0;a<k;a++){int b=-1; if(a){do b=max(0,a-6)+rng()%(a-max(0,a-6)); while(dg[b]>=(b?2:3)); dg[b]++;} dg.push_back(0);t.par.push_back(b);t.dep.push_back(a?t.dep[b]+1:0);} int od=0;for(int d:t.dep)od+=d&1; int f=(cn[0]+k-od-(cn[1]+od)<=0||cn[0]<=cn[1])==(k-od>=od)?0:1; for(int d:t.dep){int e=(d+f)&1;t.side.push_back(e);cn[e]++;who[e].push_back({q,(int)t.w.size()});t.w.push_back(0);} }
  for(int e=0;e<2;e++){ int need=nl; while(need){auto [q,a]=who[e][rng()%who[e].size()]; double pr=(1+P[q].dep[a])*(1+3.*q/p)/60; if(P[q].w[a]<2&&rnd()<pr){P[q].w[a]++;need--;}} }
  vector<char> fr[2]={vector<char>(A,1),vector<char>(B,1)},fz(nz,1); vd V[2]={vd(A),vd(B)}; int pl[2]={0,0},ed=0; vd pr; 
  for(int q=0;q<p;q++){ T&t=P[q]; double g[2]={pl[0]/(double)cn[0],pl[1]/(double)cn[1]},ge=ed/M; vi pos,zz; bool ok;
   do{ ok=true;pos.clear();zz.clear(); for(size_t a=0;a<t.par.size()&&ok;a++){int e=t.side[a]; if(!a){pr.assign(X[e].size(),0);double S=0;for(size_t y=0;y<pr.size();y++){if(fr[e][y])S+=c[e][y]/(1-g[e]*c[e][y]);pr[y]=S;} int y=upper_bound(pr.begin(),pr.end(),rnd()*S)-pr.begin(); pos.push_back(min<int>(y,pr.size()-1));}
      else{ int x=pos[t.par[a]]; int lo=e?st[x]:sc[x],hi=e?st[x+1]:sc[x+1]; double S=0; pr.assign(hi-lo,0); for(int k=lo;k<hi;k++){int y=e?cy[k]:ca[k],kk=e?k:ck[k];if(fr[e][y]&&fz[cz[kk]])S+=J[0][kk]/(1-g[e]*c[e][y])/(1-ge*ic[cz[kk]]);pr[k-lo]=S;} if(!(S>0)){ok=false;break;} int k=lo+(upper_bound(pr.begin(),pr.end(),rnd()*S)-pr.begin()); if(k>=hi){ok=false;break;} pos.push_back(e?cy[k]:ca[k]);zz.push_back(cz[e?k:ck[k]]);} }
      for(size_t a=0;ok&&a<pos.size();a++)for(size_t b=0;b<a;b++) if(pos[a]==pos[b]&&t.side[a]==t.side[b]) ok=false; set<int> S(zz.begin(),zz.end()); if(S.size()!=zz.size()) ok=false; if(!ok) red+=1./p/runs; }while(!ok);
   for(size_t a=0;a<pos.size();a++){fr[t.side[a]][pos[a]]=0;V[t.side[a]][pos[a]]=t.w[a];pl[t.side[a]]++;} for(int z:zz)fz[z]=0; ed+=zz.size(); }
  vd S[5]={vd(A),vd(B),vd(A),vd(B),vd(nz)}; // slot low, slot high, number low, number high, place
  for(int a=0;a<A;a++)for(int k=st[a];k<st[a+1];k++){int b=cy[k],z=cz[k];double ix=fr[0][a]/(1-c[0][a]),iy=fr[1][b]/(1-c[1][b]),il=fz[z]/(1-ic[z]); S[0][a]+=J[1][k]*iy*il/v[0][a];S[1][b]+=J[2][k]*ix*il/v[1][b];S[3][b]+=J[1][k]*V[0][a]/v[0][a]*il/(1-c[1][b]);S[2][a]+=J[2][k]*V[1][b]/v[1][b]*il/(1-c[0][a]);S[4][z]+=(J[1][k]*V[0][a]/v[0][a]*iy+J[2][k]*V[1][b]/v[1][b]*ix)/(1-ic[z]);}
  for(int j=0;j<5;j++){vd l; for(size_t q=0;q<S[j].size();q++){bool u=j==0?!fr[0][q]:j==1?!fr[1][q]:j==2?fr[0][q]:j==3?fr[1][q]:fz[q]; if(u)l.push_back(S[j][q]);} for(int b=0;b<8;b++){size_t i0=l.size()*b/8,i1=l.size()*(b+1)/8;double t=0;for(size_t q=i0;q<i1;q++)t+=l[q];R[j][b].push_back(t/(i1-i0));}}
 }
 printf("s=%d L=%d runs=%d wid=%.1f: law error %.1e in %d rounds, J*s from %.2g to %.3g, redraws per piece %.2f\n",s,L,runs,wid,worst,rounds,jmin,jmax,red);
 const char*nm[5]={"slot low","slot high","number low","number high","place"}; for(int j=0;j<5;j++){printf("  %-12s",nm[j]);double sp=0;for(auto&q:R[j]){double a=0,b=0;for(double x:q)a+=x;a/=q.size();for(double x:q)b+=(x-a)*(x-a);sp+=sqrt(b/q.size())/8;printf(" %.3f",a);}printf("   spread of one run %.3f\n",sp);}
}
