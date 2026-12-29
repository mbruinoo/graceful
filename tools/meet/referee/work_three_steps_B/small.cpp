// Machine Lemma B: every tree of the class with at most 22 nodes, by complete search. No table of rows is used.
#include "common.h"
typedef vector<pair<int,int>> Edges;
static string ahu(const vector<vector<int>>&A,int v,int p){ vector<string> k; for(int w:A[v]) if(w!=p) k.push_back(ahu(A,w,v)); sort(k.begin(),k.end()); string s="("; for(auto&x:k)s+=x; return s+")"; }
static string canon(int n,const Edges&E){
  vector<vector<int>> A(n); for(auto&e:E){A[e.first].push_back(e.second);A[e.second].push_back(e.first);}
  vector<int> deg(n),leaves; for(int i=0;i<n;i++){deg[i]=A[i].size(); if(deg[i]<=1)leaves.push_back(i);} int left=n;
  while(left>2){ left-=leaves.size(); vector<int> nx; for(int v:leaves) for(int w:A[v]) if(--deg[w]==1) nx.push_back(w); leaves=nx; }
  string best; for(int c:leaves){ string s=ahu(A,c,-1); if(best.empty()||s<best) best=s; } return best;
}
// complete search for a sum labelling: nodes in breadth-first order, forward check on the children
struct Search{
  int n,m; vector<int> order,par,col,num; vector<vector<int>> ch; int sz[2]; long nodes,limit;
  uint32_t used[2], sums;
  bool room(int c,int a){ for(int v=0;v<sz[c^1];v++){} return true; }
  // can node of colour c, hung under a node numbered a, still get a number?
  bool feas(int c,int a){ for(uint32_t fr=((1u<<sz[c])-1)&~used[c];fr;fr&=fr-1){ int v=__builtin_ctz(fr); if(!(sums>>(v+a)&1)) return true; } return false; }
  vector<int> front;                       // nodes not numbered whose parent is
  bool go(int i){
    if(i==n) return true;
    if(limit && ++nodes>limit) return false;
    int x=order[i], c=col[x], p=par[x];
    for(uint32_t fr=((1u<<sz[c])-1)&~used[c];fr;fr&=fr-1){
      int v=__builtin_ctz(fr); if(p>=0 && (sums>>(v+num[p])&1)) continue;
      num[x]=v; used[c]|=1u<<v; if(p>=0) sums|=1u<<(v+num[p]);
      bool ok=true; for(int j=i+1;j<n;j++){ int y=order[j]; if(par[y]<0) continue; int q=par[y]; bool set=false; if(q==x) set=true; else { for(int t=0;t<=i;t++) if(order[t]==q){set=true;break;} }
        if(set && !feas(col[y],num[q])){ok=false;break;} }
      if(ok && go(i+1)) return true;
      used[c]&=~(1u<<v); if(p>=0) sums&=~(1u<<(v+num[p])); num[x]=-1;
      if(limit && nodes>limit) return false;
    }
    return false;
  }
  // 1 = found (tested), 0 = none (search completed)
  int run(int nn,const Edges&E){
    n=nn; m=n-1; vector<vector<int>> A(n); for(auto&e:E){A[e.first].push_back(e.second);A[e.second].push_back(e.first);}
    mt19937 rng(12345);
    for(int attempt=0;;attempt++){
      int r=0; for(int i=0;i<n;i++) if(A[i].size()>A[r].size()) r=i; if(attempt) r=rng()%n;
      order={r}; par.assign(n,-1); col.assign(n,0); num.assign(n,-1);
      for(size_t h=0;h<order.size();h++){ int v=order[h]; vector<int> k; for(int w:A[v]) if(w!=par[v]) k.push_back(w);
        if(attempt) shuffle(k.begin(),k.end(),rng); else stable_sort(k.begin(),k.end(),[&](int a,int b){return A[a].size()>A[b].size();});
        for(int w:k){par[w]=v; col[w]=col[v]^1; order.push_back(w);} }
      sz[0]=sz[1]=0; for(int i=0;i<n;i++) sz[col[i]]++;
      used[0]=used[1]=0; sums=0; nodes=0; limit = attempt<40 ? (20000L<<(attempt/4)) : 0;
      if(go(0)){ uint32_t u[2]={0,0},s=0; for(int i=0;i<n;i++){ assert(num[i]>=0&&num[i]<sz[col[i]]); u[col[i]]|=1u<<num[i]; }
        for(auto&e:E){ int t=num[e.first]+num[e.second]; assert(t<m && !(s>>t&1)); s|=1u<<t; } assert(u[0]==(1u<<sz[0])-1 && u[1]==(1u<<sz[1])-1); return 1; }
      if(!(limit && nodes>limit)) return 0;
    }
  }
};
int main(int argc,char**argv){
  int N=atoi(argv[1]);
  unordered_map<string,int> idx; vector<pair<string,pair<int,Edges>>> trees; long words=0;
  string w;
  function<void(int)> rec=[&](int tot){           // tot = cap + letters so far
    if(tot+1<=N){ words++; string v=w+"e"; Edges E; int nn=0,prev=nn++; for(char c:v){ int u=addLetter(lid(c),E,nn); E.push_back({prev,u}); prev=u; }
      assert(nn==tot+1); string k=canon(nn,E); if(!idx.count(k)){ idx[k]=trees.size(); trees.push_back({v,{nn,E}}); } }
    for(int l=0;l<10;l++) if(tot+nodesOf(l)+1<=N){ w+=LET[l]; rec(tot+nodesOf(l)); w.pop_back(); } };
  rec(1);
  printf("words %ld, different trees %zu\n",words,trees.size()); fflush(stdout);
  atomic<size_t> nx{0}; mutex mu; vector<size_t> none;
  auto work=[&](){ Search S; for(size_t i;(i=nx++)<trees.size();) if(!S.run(trees[i].second.first,trees[i].second.second)){ lock_guard<mutex> g(mu); none.push_back(i); printf("none: %s (%d nodes)\n",trees[i].first.c_str(),trees[i].second.first); fflush(stdout); } };
  vector<thread> th; for(int i=0;i<(int)thread::hardware_concurrency();i++) th.emplace_back(work); for(auto&t:th) t.join();
  printf("trees without an alpha-labelling: %zu\n",none.size());
}
