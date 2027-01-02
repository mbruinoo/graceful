// N(a,b) for every rooted tree T on n nodes: root on 0, the others on 1..n without a, lengths 1..n without b (all nodes told apart).
// L(T) = sum_a N(a,a).  L(T planted) = N(n,n) + sum_b N(n+1-b,b).  Prints the least of L(Tplanted)/N(a,a) and n L(Tplanted)/L(T), and zeros.
// g++ -O2 -o classes classes.cpp; ./classes n [show]
#include <bits/stdc++.h>
using namespace std; int n,A,B; typedef vector<vector<int>> M; map<string,M> N; vector<vector<int>> g; int par[32];
int fnd(int x){while(par[x]!=x)x=par[x];return x;}
string ahu(int v,int p,double&a){vector<string>c;for(int w:g[v])if(w!=p)c.push_back(ahu(w,v,a));sort(c.begin(),c.end());int r=1;for(size_t i=1;i<c.size();i++){r=c[i]==c[i-1]?r+1:1;a*=r;}string s="(";for(auto&t:c)s+=t;return s+")";}
map<string,pair<double,long>> cnt;
void rec(int d){if(d==B)d--;if(!d){double a=1;string s=ahu(0,-1,a);auto&q=cnt[s];q.first=a;q.second++;return;}
 for(int i=0;i+d<=n;i++){if(i==A||i+d==A)continue;int a=fnd(i),b=fnd(i+d);if(a==b)continue;par[a]=b;g[i].push_back(i+d);g[i+d].push_back(i);rec(d-1);g[i].pop_back();g[i+d].pop_back();par[a]=a;}}
int main(int c,char**v){n=atoi(v[1]);bool show=c>2;
 for(A=1;A<=n;A++)for(B=1;B<=n;B++){if(A!=B&&A+B!=n+1&&!show)continue;iota(par,par+32,0);g.assign(n+1,{});cnt.clear();rec(n);
  for(auto&[s,q]:cnt){auto&m=N[s];if(m.empty())m.assign(n+1,vector<int>(n+1,0));m[A][B]=(int)(q.first*q.second);}}
 double w=1e9,w2=1e9;string ws,w2s;int viol=0,zero=0,zanti=0;
 for(auto&[s,m]:N){double L=0,P=m[n][n],mx=0;for(int a=1;a<=n;a++)L+=m[a][a],mx=max(mx,(double)m[a][a]),P+=m[n+1-a][a];
  if(!P)zero++;if(P==m[n][n])zanti++;double r=mx?P/mx:1e9,r2=L?n*P/L:1e9;if(r<1){if(viol++<12)printf("  class above: %s max %.0f planted %.0f L %.0f\n",s.c_str(),mx,P,L);}
  if(r<w)w=r,ws=s;if(r2<w2)w2=r2,w2s=s;
  if(show){printf("%s L=%.0f planted=%.0f\n",s.c_str(),L,P);for(int a=1;a<=n;a++){for(int b=1;b<=n;b++)printf("%6d",m[a][b]);puts("");}}}
 printf("n=%d trees %zu planted zero %d; anti-diagonal empty %d; classes above %d; least planted/class %.3f %s; least n planted/L %.3f %s\n",n,N.size(),zero,zanti,viol,w,ws.c_str(),w2,w2s.c_str());}
