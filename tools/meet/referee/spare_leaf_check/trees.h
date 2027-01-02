// Rooted trees as sorted lists of child ids. id 0 = single node.
#pragma once
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <string>
#include <vector>
typedef uint64_t u64;
typedef unsigned __int128 u128;
static inline u64 mix(u64 x){ x+=0x9e3779b97f4a7c15ULL; x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL; x=(x^(x>>27))*0x94d049bb133111ebULL; return x^(x>>31); }
struct Forest {
  std::vector<std::vector<int>> ch; std::vector<int> sz; std::vector<u64> h; std::vector<double> aut;
  std::map<std::vector<int>,int> id;
  int make(std::vector<int> c){
    std::sort(c.begin(),c.end());
    auto it=id.find(c); if(it!=id.end()) return it->second;
    int n=1; u64 s=0; double a=1; int run=0;
    for(size_t i=0;i<c.size();i++){ n+=sz[c[i]]; s+=mix(h[c[i]]); run=(i&&c[i]==c[i-1])?run+1:1; a*=aut[c[i]]*run; }
    int r=ch.size(); ch.push_back(c); sz.push_back(n); h.push_back(mix(s+17)); aut.push_back(a); id[c]=r; return r;
  }
  // all rooted trees with exactly n nodes, for n=1..N
  std::vector<std::vector<int>> by;
  void all(int N){
    by.assign(N+1,{}); by[1]={make({})};
    for(int n=2;n<=N;n++){
      std::vector<int> pool; for(int k=1;k<n;k++) for(int t:by[k]) pool.push_back(t);
      std::vector<int> cur;
      // multisets of subtrees with total size n-1, indices non-increasing
      auto rec=[&](auto&&self,int rem,int maxi)->void{
        if(!rem){ by[n].push_back(make(cur)); return; }
        for(int i=0;i<=maxi;i++){ int t=pool[i]; if(sz[t]>rem) break; cur.push_back(t); self(self,rem-sz[t],i); cur.pop_back(); }
      };
      rec(rec,n-1,(int)pool.size()-1);
    }
  }
  std::string str(int t){ std::string s="("; for(int c:ch[t]) s+=str(c); return s+")"; }
};
