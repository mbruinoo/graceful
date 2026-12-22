// Graceful Hamiltonian paths on slots 0..m-1, brackets placed longest first. run(m,s): slot s is an end.  all(m): every path, once.
#include <bits/stdc++.h>
struct Gen{int m,s0;int d[64],e[64],nb[64][2];std::function<void(const std::string&)>f;
 void go(int l){if(l==0){std::string w;int p=-1,x=s0;while(1){w.push_back(x);int y=-1;for(int i=0;i<d[x];i++)if(nb[x][i]!=p)y=nb[x][i];if(y<0)break;p=x;x=y;}if((int)w.size()==m)f(w);return;}
  for(int a=0;a+l<m;a++){int b=a+l;int A=a==s0?1:2,B=b==s0?1:2;if(d[a]>=A||d[b]>=B||e[a]==b)continue;
   int x=e[a],y=e[b];nb[a][d[a]++]=b;nb[b][d[b]++]=a;int ox=e[x],oy=e[y];e[x]=y;e[y]=x;go(l-1);e[x]=ox;e[y]=oy;d[a]--;d[b]--;}}
 void all(int m_){m=m_;s0=-1;for(int i=0;i<m;i++)d[i]=0,e[i]=i;goA(m-1);}
 void goA(int l){if(l==0){for(int x=0;x<m;x++)if(d[x]==1){if(e[x]<x)continue;s0=x;go(0);s0=-1;return;}return;}
  for(int a=0;a+l<m;a++){int b=a+l;if(d[a]>=2||d[b]>=2||e[a]==b)continue;int x=e[a],y=e[b];nb[a][d[a]++]=b;nb[b][d[b]++]=a;int ox=e[x],oy=e[y];e[x]=y;e[y]=x;goA(l-1);e[x]=ox;e[y]=oy;d[a]--;d[b]--;}}
 void run(int m_,int s){m=m_;s0=s;for(int i=0;i<m;i++)d[i]=0,e[i]=i;go(m-1);}};
