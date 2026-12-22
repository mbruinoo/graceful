// INSERT + one old leaf moved, random lines with v on 0, deg v >= 3, no leaf on v: share of nodes q on which a leg of k fits (readiness ignored).  ./share1 n lines seed k
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;typedef unsigned long long U;int n,N;static long bud;
static bool rec(int l,vector<int>u,int*lo,mt19937&rng){if(!l)return true;if(--bud<0)return false;vector<int>s(N-l+1);iota(s.begin(),s.end(),0);shuffle(s.begin(),s.end(),rng);for(int i:s)if(u[i]!=u[i+l]){auto w=u;int a=u[i],b=u[i+l];for(int&z:w)if(z==a)z=b;lo[l]=i;if(rec(l-1,w,lo,rng))return true;if(bud<0)return false;}return false;}
int main(int c,char**v){n=atoi(v[1]);N=n-1;int T=atoi(v[2]);mt19937 rng(atoi(v[3]));int K=atoi(v[4]),M=N+K;vector<array<int,40>>L;long tr=0;while((int)L.size()<T&&++tr<20000000){array<int,40>lo;bud=2000;vector<int>u(n);iota(u.begin(),u.end(),0);if(!rec(N,u,lo.data(),rng))continue;int d[40]={0};for(int l=1;l<=N;l++)d[lo[l]]++,d[lo[l]+l]++;bool ok=d[0]>=3;for(int l=1;l<=N;l++)if(!lo[l]&&d[l]==1)ok=false;if(ok)L.push_back(lo);}
 double s0=0,s1=0;int z0=0,z1=0;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:s0,s1,z0,z1)
 for(int z=0;z<(int)L.size();z++){auto&lo=L[z];int d[40]={0};for(int l=1;l<=N;l++)d[lo[l]]++,d[lo[l]+l]++;vector<char>A(n,0),B(n,0);
  for(int y=0;y<n;y++){if(y&&d[y]>1)continue;int nw=K+(y>0),f=-1;for(int l=1;l<=N;l++)if(y&&(lo[l]==y||lo[l]+l==y))f=lo[l]==y?y+l:lo[l];int S[6];
   function<void(int,int)>ch=[&](int i,int from){if(i<nw){for(int s=from;s<=M;s++){S[i]=s;ch(i+1,s+1);}return;}
    int pos[40],j=0;for(int s=0;s<n;s++){if(y&&s==y)continue;for(bool g=true;g;){g=false;for(int t=0;t<nw;t++)if(S[t]==j){j++;g=true;}}pos[s]=j++;}
    U us=0;for(int l=N;l>=1;l--){if(y&&(lo[l]==y||lo[l]+l==y))continue;int x=pos[lo[l]+l]-pos[lo[l]];if(us>>x&1)return;us|=1ULL<<x;}int Q[6];copy(S,S+nw,Q);
    do{U w=us;auto put=[&](int l){if(!l||(w>>l&1))return false;w|=1ULL<<l;return true;};if(y&&!put(abs(pos[f]-Q[K])))continue;bool g=true;for(int i=0;i+1<K&&g;i++)g=put(abs(Q[i]-Q[i+1]));if(!g)continue;int m=1;while(w>>m&1)m++;for(int i=0;i<n;i++)if(!(y&&i==y)&&abs(pos[i]-Q[0])==m)(y?B:A)[i]=1;}while(next_permutation(Q,Q+nw));};
   ch(0,1);}
  int a=0,b=0;for(int i=0;i<n;i++)a+=A[i],b+=A[i]|B[i];s0+=1.*a/n;s1+=1.*b/n;z0+=!a;z1+=!b;}
 int t=L.size();printf("leg %d nodes %d lines %d, no leaf on v: share of q, INSERT %.2f (none %d), with one leaf moved %.2f (none %d)\n",K,n,t,s0/t,z0,s1/t,z1);}
