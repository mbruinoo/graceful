// Literal enumeration of ALL closed walks of 1..k slots (k<=5), nested loops, no max-plus algebra.  brute5 cert.txt ...
// cert.txt: k N S / a[1..N] / b[0..N]. Least total allowed is -S<=b<=0, every closed walk a+b(parents) <= 0.
// The largest slot (first, if repeated) starts the walk, so each walk is met at least once.
#include <bits/stdc++.h>
using namespace std; int main(int c,char**v){for(int f=1;f<c;f++){ifstream in(v[f]);int k,N,S;in>>k>>N>>S;vector<int>a(N+1),b(N+1);for(int i=1;i<=N;i++)in>>a[i];for(int&x:b)in>>x;assert(in);
 for(int x:b)assert(x<=0&&x>=-S); const int I=-300000000; int M=N+1; vector<int>W(M*M,I),T(M*M,I);
 for(int x=1;x<=N;x++)for(int y=1;y<=N;y++){int q=I;if(x+y<=N)q=max(q,b[x+y]);if(x-y>=0)q=max(q,b[x-y]);if(q>I){assert(abs(a[x]+q)<100000000);W[x*M+y]=T[y*M+x]=a[x]+q;}}
 vector<long long> mx(k+1,-1e18),num(k+1);
 #pragma omp parallel for schedule(dynamic)
 for(int s=1;s<=N;s++){vector<long long> m(k+1,-1e18),n(k+1); const int*ws=&W[s*M],*ts=&T[s*M]; m[1]=ws[s];n[1]=1;
  for(int x=1;x<=s;x++){ if(ws[x]<=I)continue; if(k>=2){m[2]=max(m[2],(long long)0+ws[x]+ts[x]);n[2]++;}
   for(int y=1;y<=s&&k>=3;y++){int w=W[x*M+y];if(w<=I)continue; int A=ws[x]+w; if(ts[y]>I)m[3]=max(m[3],(long long)A+ts[y]);n[3]++;
    for(int z=1;z<=s&&k>=4;z++){int q=W[y*M+z];if(q<=I)continue;int B=A+q; if(ts[z]>I)m[4]=max(m[4],(long long)B+ts[z]);n[4]++;
     if(k>=5){const int*wz=&W[z*M];int r=2*I;for(int u=1;u<=s;u++){int h=wz[u]+ts[u];r=max(r,h);} if(r>I/2)m[5]=max(m[5],(long long)B+r);n[5]+=s;}}}}
  #pragma omp critical
  for(int j=1;j<=k;j++){mx[j]=max(mx[j],m[j]);num[j]+=n[j];}}
 long long t=2ll*b[0],w=-1e18,q=0;for(int i=1;i<=N;i++)t+=a[i]+b[i];for(int j=1;j<=k;j++){w=max(w,mx[j]);q+=num[j];}
 printf("%s: bound %d, %d nodes: heaviest closed walk %lld (%.3g walks), leaves - 2 >= %lld/%d = %.5f  %s\n",v[f],k,N+1,w,(double)q,t,S,(double)t/S,w<=0&&t>0?"NO PATH":"no certificate");}}
