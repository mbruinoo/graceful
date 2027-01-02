// Lemma S, all trees from stdin (edge lists) with at least P piles, every v that is no leaf, every choice; path starts;
// then random trees with the even nodes prescribed near v.
#include "start.h"
#include <iostream>
#include <sstream>
#include <map>
#include <string>
#include <random>
map<string,long long> cnt; long long few=0,nt=0,nv=0,nopath=0;
void test(const Tree&T,bool paths){
  int n=T.adj.size(); vector<int> W2; for(int i=0;i<n;i++) if(T.deg[i]%2==0) W2.push_back(i);
  auto chk=[&](Start&S){ int k; int r=checkStart(T,S,W2,k); if(r){ printf("FAIL %s code %d n %d\n",S.name,r,n); exit(1);} cnt[string(S.name)+(k==0?" even":k==1?" m decides":" o outside")]++; };
  for(int v=0;v<n;v++) if(T.deg[v]>1){ nv++; long long c0=0; for(auto&q:cnt) c0+=q.second;
    Starts X(T,v,W2,chk); X.run(); few+=X.few; long long c1=0; for(auto&q:cnt) c1+=q.second; if(c1==c0&&!X.few){ printf("FAIL no start\n"); exit(1);}
    if(!paths) continue;
    vector<int> q{v}; function<void()> dfs=[&](){ int x=q.back(); if(q.size()>1&&T.deg[x]>1){ bool f; auto R=pathStarts(T,q,W2,true,f); if(f){ printf("FAIL free shift\n"); exit(1);} if(R.empty()) nopath++; for(auto&S:R) chk(S);} if(q.size()==7) return; for(int y:T.adj[x]) if(find(q.begin(),q.end(),y)==q.end()){ q.push_back(y); dfs(); q.pop_back(); } }; dfs(); } }
int piles(const Tree&T){ int p=0; for(auto&a:T.adj){ bool l=false; for(int y:a) l|=T.deg[y]==1; p+=l; } return p; }
int main(int c,char**a){ int P=6; string ln; while(getline(cin,ln)){ istringstream is(ln); vector<int> e; int x; while(is>>x) e.push_back(x); int n=e.size()/2+1; Tree T; T.adj.resize(n); for(size_t i=0;i<e.size();i+=2){ T.adj[e[i]].push_back(e[i+1]); T.adj[e[i+1]].push_back(e[i]); } for(auto&b:T.adj) T.deg.push_back(b.size()); if(piles(T)<P) continue; nt++; test(T,true); }
  printf("trees %lld, pairs (tree,v) %lld, too few piles for S4/S6 %lld, paths without spare %lld\n",nt,nv,few,nopath); for(auto&q:cnt) printf("  %-20s %lld\n",q.first.c_str(),q.second);
  if(few) { puts("FAIL: piles"); return 1; }
  mt19937 R(5); nt=nv=0; cnt.clear();
  for(int it=0;it<60000;it++){ int n=8+R()%12; Tree T; T.adj.resize(n); int near=R()%3; for(int i=1;i<n;i++){ int lo=i>6&&near==1? max(0,i-4):0; int j=near==2? R()%min(i,5): lo+R()%(i-lo); T.adj[i].push_back(j); T.adj[j].push_back(i);} 
    // node 0 = v; prescribe a random set of even nodes inside the ball of radius 2 (at most 4), all others odd
    vector<int> ev; int k=R()%5; int x=0; ev.push_back(0); while((int)ev.size()<k){ int b=ev[R()%ev.size()]; x=T.adj[b][R()%T.adj[b].size()]; bool h=false; for(int y:ev) h|=y==x; if(!h) ev.push_back(x); else if(R()%9==0) break; } if(k==0||R()%3==0) ev.erase(ev.begin());
    auto add=[&](int p){ T.adj.push_back({p}); T.adj[p].push_back(T.adj.size()-1); };
    for(int i=0;i<n;i++){ bool e=find(ev.begin(),ev.end(),i)!=ev.end(); if((T.adj[i].size()%2==0)!=e) add(i); if(R()%2) { add(i); add(i);} }
    for(auto&b:T.adj) T.deg.push_back(b.size()); if(T.deg[0]<2||piles(T)<P) continue; nt++; 
    // only v=0 and its surroundings matter
    test(T,it%10==0); }
  printf("random trees %lld, pairs %lld, too few %lld\n",nt,nv,few); for(auto&q:cnt) printf("  %-20s %lld\n",q.first.c_str(),q.second); return few!=0; }
