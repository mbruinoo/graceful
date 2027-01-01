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
 long shifts=0,bad=0,stuck=0,ties=0;double worst=1e18,mn=1e300;string ms,ws;map<string,double>best;
 for(auto&[s,r]:M){double N=r.c*r.aut;if(N<mn)mn=N,ms=s;}
 for(auto&[s,r]:M){double N=r.c*r.aut;set<string>seen;
  for(int x=0;x<n;x++)for(int y0:r.g[x]){int p=x,y=y0;while(1){ // y = a node down a bare path from x
    if(r.g[y].size()>1&&r.g[x].size()>1){G h=r.g;for(int w:r.g[y])if(w!=p){h[y].erase(find(h[y].begin(),h[y].end(),w));h[x].push_back(w);replace(h[w].begin(),h[w].end(),y,x);}
     double a;string t=canon(h,a);if(t!=s&&seen.insert(t).second){shifts++;auto&q=M[t];double K=q.c*q.aut;if(K<N){bad++;if(K/N<worst)worst=K/N,ws=s+" -> "+t;}if(K==N)ties++;best[t]=max(best[t],K/N);}}
    if(r.g[y].size()!=2)break;int nx=r.g[y][0]==p?r.g[y][1]:r.g[y][0];p=y;y=nx;}}}
 for(auto&[s,r]:M)if(best.count(s)&&best[s]<1)stuck++;
 G P(n);for(int i=1;i<n;i++){P[i].push_back(i-1);P[i-1].push_back(i);}double a;string ps=canon(P,a);
 printf("n=%d trees %zu shifts %ld lower %ld equal %ld worst ratio %.3f %s\n  trees with no good predecessor %ld; with none at all %ld; fewest N=%.0f at %s%s; path N=%.0f\n",n,M.size(),shifts,bad,ties,bad?worst:1,ws.c_str(),stuck,(long)(M.size()-best.size()),mn,ms.c_str(),ms==ps?" (path)":"",M[ps].c*a);
 if(c>2){vector<pair<double,string>>o;for(auto&[s,r]:M)o.push_back({r.c*r.aut,s});sort(o.begin(),o.end());for(int i=0;i<8&&i<(int)o.size();i++)printf("   %.0f %s\n",o[i].first,o[i].second.c_str());}}
