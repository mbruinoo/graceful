// one.cpp LIMIT TRIES < file of "id far n par[1..n-1] ; t"  : is slot t of the root reached?  random depth-first search, longest edges first (row+column = 0,1,2,...).
// answers: id t 1 rows/columns...   or   id t 0 (not found; "exhausted" when the search was complete, so the slot does not exist)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <random>
#include <iostream>
#include <sstream>
#include <algorithm>
#include <omp.h>
using namespace std;
struct P{int n,f,g,t;vector<int>par,side;vector<vector<int>>ad;vector<int>pos,un;vector<int>row[2];long lim,nodes;mt19937 r;bool cut;
  // each vertex: side 0 rows (f), side 1 columns (g)
  void put(int u,int p){pos[u]=p;row[side[u]][p]=u;for(int w:ad[u])un[w]--;}
  void del(int u){row[side[u]][pos[u]]=-1;pos[u]=-1;for(int w:ad[u])un[w]++;}
  bool ok(int u,int p,int s){ // u goes to p: every edge to a placed neighbour must have a sum not used yet and none twice; used[] kept outside
    for(int w:ad[u])if(pos[w]>=0){int q=pos[w]+p;if(q<s||used[q])return false;}return true;}
  vector<char>used;
  bool go(int s){while(s<n-1&&used[s])s++;if(s==n-1){return true;}if(++nodes>lim){cut=true;return false;}
    struct C{int u,p,v,q,sc;};vector<C> c;
    for(int i=max(0,s-g+1);i<=min(f-1,s);i++){int j=s-i;int x=row[0][i],y=row[1][j];if(x>=0&&y>=0)continue;
      if(x>=0||y>=0){int a=x>=0?x:y,p=x>=0?j:i;if(un[a])for(int w:ad[a])if(pos[w]<0&&w)if(ok(w,p,s))c.push_back({w,p,-1,0,(int)(r()%64)-6*(int)ad[w].size()*0});}
      else {for(int w=1;w<n;w++)if(pos[w]<0&&pos[par[w]]<0&&par[w]){int u=side[w]?par[w]:w,v=side[w]?w:par[w];if(ok(u,i,s)&&ok(v,j,s))c.push_back({u,i,v,j,(int)(r()%64)+40});}}}
    // same leaf choices at one node are the same: keep one leaf per (node,place)
    sort(c.begin(),c.end(),[](const C&a,const C&b){return a.sc<b.sc;});
    vector<long> seen;for(auto&e:c){long key=-1;if(e.v<0&&ad[e.u].size()==1){key=ad[e.u][0]*1000L+e.p;if(find(seen.begin(),seen.end(),key)!=seen.end())continue;seen.push_back(key);}
      auto add=[&](int u,int p){for(int w:ad[u])if(pos[w]>=0)used[pos[w]+p]=1;put(u,p);};auto rem=[&](int u){int p=pos[u];del(u);for(int w:ad[u])if(pos[w]>=0)used[pos[w]+p]=0;};
      // two new sums of one node differ, and the second node is checked again after the first
      add(e.u,e.p);bool k=true;if(e.v>=0){k=ok(e.v,e.q,s);if(k)add(e.v,e.q);}
      if(k&&used[s]&&go(s+1))return true;if(k&&e.v>=0)rem(e.v);rem(e.u);if(cut)return false;}
    return false;}
  int run(long L,int tries,int seed){for(int k=0;k<tries;k++){r.seed(seed*977+k);pos.assign(n,-1);un.assign(n,0);for(int u=0;u<n;u++)un[u]=ad[u].size();row[0].assign(f,-1);row[1].assign(g,-1);used.assign(2*n,0);lim=L;nodes=0;cut=false;put(0,t);if(go(0))return 1;if(!cut)return 0;}return -1;}};
int main(int c,char**v){long L=atol(v[1]);int T=atoi(v[2]);vector<string> in;string l;while(getline(cin,l))in.push_back(l);vector<string> out(in.size());
#pragma omp parallel for schedule(dynamic,1)
  for(size_t q=0;q<in.size();q++){istringstream s(in[q]);string id;P p;s>>id>>p.n>>p.t;p.par.assign(p.n,-1);p.side.assign(p.n,0);p.ad.resize(p.n);p.f=1;p.g=0;for(int u=1;u<p.n;u++){s>>p.par[u];p.ad[u].push_back(p.par[u]);p.ad[p.par[u]].push_back(u);p.side[u]=1-p.side[p.par[u]];(p.side[u]?p.g:p.f)++;}
    int r=p.run(L,T,1);ostringstream o;o<<id<<" "<<p.t<<" "<<r;if(r==1)for(int u=0;u<p.n;u++)o<<" "<<p.pos[u];out[q]=o.str();}
  for(auto&o:out)puts(o.c_str());}
