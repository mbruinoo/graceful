// random trees, random k-gracious labellings (found by shuffled search), lift to 2k. usage: rndk n k trees labs seed
#include "lab.h"
int main(int c,char**v){ int n=atoi(v[1]),k=atoi(v[2]),NT=atoi(v[3]),NL=atoi(v[4]); mt19937 rng(atoi(v[5])); long long tested=0,fail=0; int m=n-1;
  for(int t=0;t<NT;t++){ Tree T; T.n=n;T.m=m;T.par={-1};T.col={0};
    for(int i=1;i<n;i++){int mode=t%3; int p= mode==0? rng()%i : mode==1? (rng()%3? rng()%min(i,3): i-1) : (i<=2?0:i-2); T.par.push_back(p); T.col.push_back(!T.col[p]);}
    for(int l=0;l<NL;l++){ vector<int> nv(k),ne(k),f(n); for(int x=0;x<=m;x++)nv[x%k]++; for(int x=1;x<=m;x++)ne[x%k]++; long long steps=0;
      function<bool(int)> rec=[&](int i){ if(i==n) return true; if(++steps>100000) return false; vector<int> ord(k); iota(ord.begin(),ord.end(),0); shuffle(ord.begin(),ord.end(),rng);
        for(int x:ord){ if(!nv[x])continue; int d=0; if(i){ d=T.col[i]?x-f[T.par[i]]:f[T.par[i]]-x; d=((d%k)+k)%k; if(!ne[d])continue; ne[d]--; } nv[x]--; f[i]=x; bool r=rec(i+1); nv[x]++; if(i)ne[d]++; if(r)return true; } return false; };
      if(!rec(0)) continue; tested++;
      bool ok=false; Enum L(T,2*k); for(int i=0;i<n;i++)L.al[i]=(1ULL<<f[i])|(1ULL<<(f[i]+k)); L.cb=[&](const vector<int>&){ok=true;return false;}; L.run();
      if(!ok){fail++; if(fail<=1){printf("FAIL par");for(int i=1;i<n;i++)printf(" %d",T.par[i]); printf(" f"); for(int x:f)printf(" %d",x); puts("");}} } }
  printf("n=%d k=%d tested %lld fail %lld\n",n,k,tested,fail); }
