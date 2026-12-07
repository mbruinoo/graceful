// reads trees: "n root target e1a e1b e2a e2b ..." per line; prints 1 if some graceful labelling has f(root)=target.
#include <bits/stdc++.h>
using namespace std;
int n; vector<int> ord,par; vector<int> lab; unsigned usedL,usedD;
bool rec(int i){
  if(i==n) return true;
  int v=ord[i], p=lab[par[v]];
  for(int x=0;x<n;x++){
    if(usedL>>x&1) continue; int L=abs(x-p); if(usedD>>L&1) continue;
    lab[v]=x; usedL|=1u<<x; usedD|=1u<<L;
    if(rec(i+1)) return true;
    usedL&=~(1u<<x); usedD&=~(1u<<L);
  }
  return false;
}
int main(){
  int root,target;
  while(scanf("%d %d %d",&n,&root,&target)==3){
    vector<vector<int>> adj(n);
    for(int i=0;i<n-1;i++){int a,b;scanf("%d %d",&a,&b);adj[a].push_back(b);adj[b].push_back(a);}
    ord.assign(1,root); par.assign(n,-1); vector<char> seen(n,0); seen[root]=1;
    for(size_t k=0;k<ord.size();k++) for(int w:adj[ord[k]]) if(!seen[w]){seen[w]=1;par[w]=ord[k];ord.push_back(w);}
    lab.assign(n,-1); lab[root]=target; usedL=1u<<target; usedD=0;
    printf("%d\n",(int)rec(1)); fflush(stdout);
  }
}
