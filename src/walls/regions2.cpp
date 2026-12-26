// ./regions2 n : regions when positions must differ too. Hyperplanes x_u=x_v and y_e=+-y_f in R^(n-1) (x_0=0).
// Counts points of F_q off all of them for several primes, fits the monic degree n-1 polynomial, checks it on spare primes,
// regions = |chi(-1)| (Zaslavsky; finite field method of Crapo-Rota / Athanasiadis).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include "../treegen.h"
using namespace std; typedef long long ll; typedef __int128 L;
int n,q; vector<int> par; int x[16]; bool pos[200],len[200];
ll rec(int i){ if(i==n) return 1; ll s=0; for(int a=0;a<q;a++) if(!pos[a]){ int y=(a-x[par[i]]+q)%q; if(len[y]) continue; pos[a]=1; len[y]=len[(q-y)%q]=1; x[i]=a; s+=rec(i+1); pos[a]=0; len[y]=len[(q-y)%q]=0; } return s; }
int main(int c,char**v){ n=atoi(v[1]); int m=n-1; vector<int> P; for(int p=n==6?17:29;(int)P.size()<m+2;p+=2){ bool ok=true; for(int d=3;d*d<=p;d+=2) if(p%d==0) ok=false; if(ok) P.push_back(p); }
  TreeGen g(n); while(g.next()){ g.parents(par); vector<ll> val; for(int p:P){ q=p; x[0]=0; pos[0]=1; val.push_back(rec(1)); pos[0]=0; }
    auto at=[&](int X){ // Lagrange of value - X^m through the first m primes, as a rational
      long double r=0; for(int i=0;i<m;i++){ long double t=val[i]; long double pw=1; for(int k=0;k<m;k++) pw*=P[i]; t-=pw; for(int j=0;j<m;j++) if(j!=i) t=t*(X-P[j])/(P[i]-P[j]); r+=t; } long double pw=1; for(int k=0;k<m;k++) pw*=X; return r+pw; };
    printf("n=%d tree",n); for(int i=1;i<n;i++) printf(" %d",par[i]); printf(": regions %.3Lf; spare primes",at(-1)*(m%2?-1:1)); for(int i=m;i<(int)P.size();i++) printf(" %d:%s",P[i],fabsl(at(P[i])-val[i])<0.5?"ok":"MISMATCH"); puts(""); } }
