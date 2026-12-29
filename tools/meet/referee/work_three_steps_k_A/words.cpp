// all words v e to N nodes as trees up to isomorphism: must give the class counts of small.cpp
#include "common.h"
static string rooted(const vector<vector<int>>&g,int x,int p){vector<string>v;for(int y:g[x])if(y!=p)v.push_back(rooted(g,y,x));sort(v.begin(),v.end());string s="(";for(auto&a:v)s+=a;return s+")";}
static string canon(const vector<vector<int>>&g){int n=g.size();vector<int>d(n),q;for(int i=0;i<n;i++){d[i]=g[i].size();if(d[i]<=1)q.push_back(i);}int rem=n;
  while(rem>2){rem-=q.size();vector<int>r;for(int x:q)for(int y:g[x])if(--d[y]==1)r.push_back(y);q=r;}string best;for(int c:q){string s=rooted(g,c,-1);if(best.empty()||s<best)best=s;}return best;}
int main(){const int N=22;vector<unordered_set<string>>S(N+1);long words=0;
  function<void(string,int)>rec=[&](string v,int n){Tree t=build(v+"e",true);assert(t.n==n+1);vector<vector<int>>g(t.n);for(auto&e:t.E){g[e.first].push_back(e.second);g[e.second].push_back(e.first);}
    for(auto&x:g)assert(x.size()<=3);S[t.n].insert(canon(g));words++;for(int l=0;l<11;l++)if(t.n+lsize(l)<=N)rec(v+L[l],n+lsize(l));};
  rec("",1);long tot=1;for(int n=2;n<=N;n++){tot+=S[n].size();printf("n=%d trees from words %zu\n",n,S[n].size());}printf("words %ld, trees with the one-node tree %ld\n",words,tot);}
