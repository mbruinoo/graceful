// Referee ring_A. depthlaw N: every graceful path to N nodes. (i) both-end depth sum on throat paths. (ii) core inside core, in two readings:
// A: the joining bracket of the big core must pass over the small one too (small core is a core OF THE LINE); B: only the m-node path is looked at, no size condition.
#include <bits/stdc++.h>
using namespace std; int w[20],n; long c1,b1,cA,bA,cB,bB; vector<int> ex; long both,cBig,bBig;
void look(){ int a=0,b=n;for(int i=1;i<n;i++){a=max(a,min(w[i],w[i-1]));b=min(b,max(w[i],w[i-1]));}
  if(a<b){for(int p=a+1;p<=b;p++){auto d=[&](int s){return s<p?p-1-s:s-p;};c1++;b1+=d(w[0])+d(w[n-1])!=(n+1)/2-1;}}
  int t=w[0]; for(int k=1;k<n;k++){int m=n-k,lo=99,hi=-1;for(int i=k;i<n;i++)lo=min(lo,w[i]),hi=max(hi,w[i]);if(hi-lo+1!=m||abs(w[k]-w[k-1])!=m)continue;
    bool ok=1;for(int i=1;i<k;i++)ok&=min(w[i],w[i-1])<lo&&max(w[i],w[i-1])>hi;if(!ok)continue;int u=w[k-1],e=u<lo?lo-u-1:u-hi-1;
    cB++;if(e!=t){bB++;if(ex.empty())ex.assign(w,w+n),ex.push_back(m);} if(m>t){cBig++;bBig+=e!=t;}
    if(t<lo){cA++;bA+=e!=t;} if(m>t&&t>hi)both++; }}
void rec(int i,int us,int ul){if(i==n){look();return;}for(int y=0;y<n;y++){if(us>>y&1)continue;int l=i?abs(y-w[i-1]):0;if(i&&ul>>l&1)continue;w[i]=y;rec(i+1,us|1<<y,ul|1<<l);}}
int main(int c,char**v){for(n=2;n<=atoi(v[1]);n++)rec(0,0,0);
 printf("throat paths %ld wrong %ld\nA (core of the line) %ld wrong %ld\nm' > t: %ld wrong %ld; m' > t but not A: %ld\nno condition %ld wrong %ld; first:",c1,b1,cA,bA,cBig,bBig,both,cB,bB);for(int z:ex)printf(" %d",z);puts("  (last number = m')");}
