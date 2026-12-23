// Items 4 and 5a. All alpha-labellings: sides of a and b nodes (ordered), the edge of sum s on (i, s-i), no closed walk. Balance identity (times 2) and the end lemma for every k the statement allows, on both sides.
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int a,b,n; int X[20],Y[20]; ll cnt,balbad,tests,tests2,endbad;
void leaf(){ int dA[20]={0},dB[20]={0}; bool M[20][20]={}; for(int s=0;s<n-1;s++){dA[X[s]]++;dB[Y[s]]++;M[X[s]][Y[s]]=1;}
 cnt++; int w=0; for(int i=0;i<a;i++) w+=(dA[i]-1)*(2*i-a+1); for(int j=0;j<b;j++) w+=(dB[j]-1)*(2*j-b+1); if(w) balbad++;
 for(int side=0;side<2;side++){ int f=side?b:a; int*d=side?dB:dA; for(int k=0;k<f;k++){ if(k&&d[k-1]!=1) break; tests++; tests2+=k>=2; for(int s=0;s<=k;s++) if(!(side?M[0][s]:M[s][0])) {endbad++;break;} } } }
void go(int s, array<int,20> p){ if(s==n-1){leaf();return;} for(int i=max(0,s-b+1);i<=min(s,a-1);i++){int u=p[i],v=p[a+s-i]; if(u==v)continue; auto q=p; for(int x=0;x<n;x++) if(q[x]==u)q[x]=v; X[s]=i;Y[s]=s-i; go(s+1,q);} }
int main(int c,char**v){ int N=atoi(v[1]); ll tot=0; for(n=2;n<=N;n++){ cnt=0; for(a=1;a<n;a++){ b=n-a; array<int,20> p; iota(p.begin(),p.end(),0); go(0,p);} tot+=cnt; printf("n=%d: %lld labellings\n",n,cnt);} 
 printf("all %lld; balance broken %lld; end lemma: %lld tests, %lld with k of 2 or more, broken %lld\n",tot,balbad,tests,tests2,endbad); }
