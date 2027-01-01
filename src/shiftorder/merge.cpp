// N(T) = number of graceful labellings (copies counted separately), every tree on n nodes, n <= 12.
// Compare N across the tree shift (Csikvari 2010): x,y joined by a path with bare interior; all other branches of y move to x.
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G; int n;
double aut; // automorphisms fixing the root
string ahu(const G&g,int v,int p,double&a){vector<string>c;for(int w:g[v])if(w!=p)c.push_back(ahu(g,w,v,a));sort(c.begin(),c.end());
 int r=1;for(size_t i=1;i<c.size();i++){r=c[i]==c[i-1]?r+1:1;a*=r;}string s="(";for(auto&t:c)s+=t;return s+")";}
string canon(const G&g,double&a){vector<int>d(n),q,nx;int left=n;for(int i=0;i<n;i++){d[i]=g[i].size();if(d[i]<=1)q.push_back(i);}
 while(left>2){nx.clear();left-=q.size();for(int v:q)for(int w:g[v])if(--d[w]==1)nx.push_back(w);q=nx;}
 if(q.size()==1){a=1;return ahu(g,q[0],-1,a);}
 double a1=1,a2=1;string s=ahu(g,q[0],q[1],a1),t=ahu(g,q[1],q[0],a2);a=a1*a2*(s==t?2:1);if(t<s)swap(s,t);return "["+s+t+"]";}
struct R{G g;double aut;long long c=0;};map<string,R>M;unordered_map<string,R*>fast;
int pos_[20],par[20];int fnd(int x){while(par[x]!=x)x=par[x];return x;}
void rec(int d){if(!d){G g(n);for(int k=1;k<n;k++){g[pos_[k]].push_back(pos_[k]+k);g[pos_[k]+k].push_back(pos_[k]);}
  double a;string s=canon(g,a);auto&r=M[s];if(!r.c){r.g=g;r.aut=a;}r.c++;return;}
 for(int i=0;i+d<n;i++){int a=fnd(i),b=fnd(i+d);if(a==b)continue;par[a]=b;pos_[d]=i;rec(d-1);par[a]=a;}}
int main(int c,char**v){n=atoi(v[1]);iota(par,par+20,0);rec(n-1);

 long T=0,none=0,some=0,rS=0,rL=0,rSL=0,cher=0,cherbad=0,moves=0,bad=0;string w;double wr=9;
 for(auto&[s,r]:M){double N=r.c*r.aut;auto&g=r.g;struct O{int a,b,x;double K;};vector<O>o;
  for(int x=0;x<n;x++)if(g[x].size()>2){vector<vector<int>>L;for(int y0:g[x]){vector<int>l;int p=x,y=y0;while(1){l.push_back(y);if(g[y].size()!=2)break;int nx=g[y][0]==p?g[y][1]:g[y][0];p=y;y=nx;}if(g[y].size()==1)L.push_back(l);}
   if(L.size()+1<g[x].size())continue;
   sort(L.begin(),L.end(),[](auto&a,auto&b){return a.size()<b.size();});
   for(size_t i=0;i<L.size();i++)for(size_t j=i+1;j<L.size();j++){G h=g;int a=L[i][0],e=L[j].back();h[x].erase(find(h[x].begin(),h[x].end(),a));for(int&z:h[a])if(z==x)z=e;h[e].push_back(a);double au;string t=canon(h,au);auto&q=M[t];double K=q.c*q.aut;o.push_back({(int)L[i].size(),(int)L[j].size(),x,K});moves++;if(K>N)bad++;
    if(L[i].size()==1&&L[j].size()==1){/*cherry*/}}}
  if(o.empty())continue;T++;bool any=0;for(auto&q:o)any|=q.K<=N;if(!any){none++;if(none<4)printf("  none safe: %s N=%.0f\n",s.c_str(),N);}
  auto f=[&](auto key){auto it=min_element(o.begin(),o.end(),[&](const O&a,const O&b){return key(a)<key(b);});int k=key(*it);for(auto&q:o)if(key(q)==k&&q.K>N)return 1;return 0;};
  rS+=f([](const O&q){return q.a+q.b;});rL+=f([](const O&q){return -(q.a+q.b);});rSL+=f([](const O&q){return -q.b*100+q.a;});
  for(auto&q:o)if(q.a==1&&q.b==1){cher++;if(q.K>N)cherbad++;}
 }
 printf("n=%d trees %ld; no safe merge %ld; merges %ld raising %ld; rule smallest sum fails %ld, largest sum fails %ld; longest+shortest fails %ld; two leaves merged %ld raising %ld\n",n,T,none,moves,bad,rS,rL,rSL,cher,cherbad);}
