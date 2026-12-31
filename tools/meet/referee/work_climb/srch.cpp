// referee A: bipartite numbering search. in: id n target p1..p(n-1). out: id ok best labels
#include <bits/stdc++.h>
using namespace std;
int main(){
  std::mt19937 rng(12345); int id,n,tg;
  while(cin>>id>>n>>tg){
    vector<int>col(n,0); vector<vector<int>>adj(n);
    for(int i=1;i<n;i++){int p;cin>>p;col[i]=col[p]^1;adj[i].push_back(p);adj[p].push_back(i);}
    vector<int>V[2]; for(int i=0;i<n;i++)V[col[i]].push_back(i);
    int a=V[0].size(); vector<int>f(n),m(n+1); int best=0; bool ok=false;
    for(int rs=0;rs<4000&&!ok;rs++){
      vector<int>lab(n); iota(lab.begin(),lab.end(),0);
      shuffle(lab.begin(),lab.begin()+a,rng); shuffle(lab.begin()+a,lab.end(),rng);
      int k=0; for(int c=0;c<2;c++)for(int v:V[c])f[v]=lab[k++];
      fill(m.begin(),m.end(),0); int d=0;
      auto add=[&](int u,int v){if(!m[abs(f[u]-f[v])]++)d++;}; auto del=[&](int u,int v){if(!--m[abs(f[u]-f[v])])d--;};
      for(int u=0;u<n;u++)for(int v:adj[u])if(v>u)add(u,v);
      int stall=0; long it=0, lim=200000L+3000L*n;
      while(d<tg && it++<lim && stall<60000){
        int c=rng()&1; if(V[c].size()<2)c^=1; if(V[c].size()<2)break;
        int x=V[c][rng()%V[c].size()],y=V[c][rng()%V[c].size()]; if(x==y)continue;
        int old=d;
        auto swp=[&](){for(int w:adj[x])del(x,w); for(int w:adj[y])del(y,w); swap(f[x],f[y]); for(int w:adj[x])add(x,w); for(int w:adj[y])add(y,w);};
        swp(); // x,y same colour, so never adjacent
        if(d<old)swp();
        if(d>old)stall=0; else stall++;
      }
      best=max(best,d); if(d>=tg)ok=true;
    }
    cout<<id<<' '<<ok<<' '<<best; if(ok)for(int v:f)cout<<' '<<v; cout<<'\n'<<flush;
  }
}
