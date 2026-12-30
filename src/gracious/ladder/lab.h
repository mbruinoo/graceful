#include <bits/stdc++.h>
using namespace std;
struct Tree{ int n,m; vector<int> par,col,deg;
  bool read(istream&in){ string s; if(!getline(in,s)) return false; istringstream is(s); par={-1}; col={0}; int p;
    while(is>>p){ col.push_back(!col[p]); par.push_back(p);} n=par.size(); m=n-1; deg.assign(n,0);
    for(int i=1;i<n;i++){deg[i]++;deg[par[i]]++;} return true; } };
// all k-gracious labellings (node 0 down); opt: allowed[i] bitmask of residues; stop when cb returns false
struct Enum{ const Tree&T; int k; vector<int> nv,ne,lab; vector<uint64_t> al; function<bool(const vector<int>&)> cb;
  Enum(const Tree&T,int k):T(T),k(k),nv(k),ne(k),lab(T.n),al(T.n,~0ULL){ for(int x=0;x<=T.m;x++)nv[x%k]++; for(int x=1;x<=T.m;x++)ne[x%k]++; }
  bool rec(int i){ if(i==T.n) return cb(lab);
    for(int x=0;x<k;x++){ if(!nv[x]||!(al[i]>>x&1)) continue; int d=0;
      if(i){ d=T.col[i]? x-lab[T.par[i]] : lab[T.par[i]]-x; d%=k; if(d<0)d+=k; if(!ne[d]) continue; ne[d]--; }
      nv[x]--; lab[i]=x; bool go=rec(i+1); nv[x]++; if(i)ne[d]++; if(!go) return false; }
    return true; }
  void run(){ rec(0); } };
