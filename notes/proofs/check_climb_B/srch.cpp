// Reads trees: "n target z  p1 p2 ... p_{n-1}" (parent of node i, parent < i; node 0 = z),
// then n start numbers (or -1 first for random start). Local search over bipartite numberings
// (colour of node 0 gets 0..a-1) until >= target different lengths. Prints: n size numbers.
#include <bits/stdc++.h>
using namespace std;
int main(){
  mt19937 rng(12345); int n,T;
  while(cin>>n>>T){
    vector<int> par(n,-1),col(n,0),lab(n),st(n); vector<vector<int>> adj(n);
    for(int i=1;i<n;i++){cin>>par[i];col[i]=col[par[i]]^1;adj[i].push_back(par[i]);adj[par[i]].push_back(i);}
    for(int i=0;i<n;i++)cin>>st[i];
    vector<int> C[2];for(int i=0;i<n;i++)C[col[i]].push_back(i);
    int a=C[0].size(); bool done=false; long tries=0;
    while(!done){
      if(st[0]>=0&&tries==0)lab=st; else{
        for(int c=0;c<2;c++){vector<int>v;for(size_t k=0;k<C[c].size();k++)v.push_back((c?a:0)+k);shuffle(v.begin(),v.end(),rng);for(size_t k=0;k<v.size();k++)lab[C[c][k]]=v[k];}}
      vector<int>cnt(n,0);int sz=0;
      for(int i=1;i<n;i++)if(!cnt[abs(lab[i]-lab[par[i]])]++)sz++;
      auto move=[&](int u,int v){ // swap labels, return delta
        int d=0;
        auto rem=[&](int x){for(int y:adj[x]){if(x==v&&y==u)continue;if(!--cnt[abs(lab[x]-lab[y])])d--;}};
        auto add=[&](int x){for(int y:adj[x]){if(x==v&&y==u)continue;if(!cnt[abs(lab[x]-lab[y])]++)d++;}};
        rem(u);rem(v);swap(lab[u],lab[v]);add(u);add(v);return d;};
      long lim=4000000;
      for(long it=0;it<lim&&sz<T;it++){
        int c=rng()%2; if(C[c].size()<2)c^=1; int u=C[c][rng()%C[c].size()],v=C[c][rng()%C[c].size()];
        if(u==v)continue; int d=move(u,v);
        if(d>=0||rng()%2000==0)sz+=d; else move(u,v);
      }
      if(sz>=T){done=true;printf("%d %d",n,sz);for(int x:lab)printf(" %d",x);puts("");fflush(stdout);}
      if(++tries>60&&!done){printf("FAIL %d %d",n,T);for(int i=1;i<n;i++)printf(" %d",par[i]);puts("");fflush(stdout);done=true;}
    }
  }
}
