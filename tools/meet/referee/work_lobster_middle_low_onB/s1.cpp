// first writer's rule: i* = last letter i>=2 with b(w_i)>=q+1, W_i exists, >= F nodes after W_i. (S1): b(w_{i*+1}) <= q. How often is the last good-or-heavy letter heavy?
// s1 SEC SEED Cmin F : random irregular words, all p,q>=Cmin
#include "lib.hpp"
#include <chrono>
int main(int c,char**v){double sec=atof(v[1]);rng.seed(atoi(v[2]));int C=atoi(v[3]),F=atoi(v[4]);auto t0=chrono::steady_clock::now();long long w1=0,s1=0,hv=0,gd=0,no=0,ks[5]={0};
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){string w;int t=30+4*C+rng()%50,m=rng()%4;while(nodes(w)<t||w.size()%2){int z=rng()%10;bool l=nodes(w)<t/2;string s(1,'0'+rng()%3);if(m==1&&z<8)s=l?"10":"01";if(m==2&&z<8)s=z&1?"20":"02";if(m==3&&z<8)s=l?"01":"10";if(irr(w+s))w+=s;else{string u=w+char('0'+rng()%3);if(irr(u))w=u;}}
  int n=w.size();V a(n+1),b(n+1);for(int i=0;i<n;i++){a[i+1]=a[i]+on(w[i],i&1,0);b[i+1]=b[i]+on(w[i],i&1,1);}w1++;int A=a[n],B=b[n];
  for(int p=C;p<A;p++)for(int q=C;q<B;q++){auto e=[&](int i){int x=i;while(x<n&&a[x+1]-a[i]<=p)x++;return x;};int is=-1;for(int i=n-1;i>=1;i--){if(B-b[i]<q+1)continue;int x=e(i);if(x>=n||A+B-a[x+1]-b[x+1]<F)continue;is=i;break;}
    if(is<7||B-b[is+1]>q)continue;s1++;bool f=false;for(int i=is;i>=is-6;i--){int x=e(i);if(b[x+1]-b[i]>q){hv++;f=true;break;}bool g=false;for(int k=i+1;k<=x;k++)if(a[k]-a[i]==p&&b[k]-b[i]<q)g=true;if(g){gd++;f=true;break;}}if(!f)no++;}}
 printf("words %lld, readings ended by (S1) %lld: good %lld, heavy %lld, neither %lld (F=%d)\n",w1,s1,gd,hv,no,F);}
