// The end-place lemma (section 3 of ../three_legs_B_30dec.md), built exactly as proved: no search.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>
using std::vector;
typedef vector<int> V;
static bool excepted(int n,int s){ return s>=1 && n==4*s+1; }
static V zig(int n){ V p(n); for(int i=0;i<n;i++) p[i]=i/2; return p; }
static V rev(V p){ std::reverse(p.begin(),p.end()); return p; }
// in each colour: place t -> (size of the colour) - 1 - t
static V insideout(V p){ int n=p.size(); for(int i=0;i<n;i++) p[i]=((i%2)?n/2:(n+1)/2)-1-p[i]; return p; }
static V stackp(V A,const V&B){ int m=A.size();
  for(int j=0;j<(int)B.size();j++) A.push_back(B[j]+(((m+j)%2)?m/2:(m+1)/2)); return A; }
static std::map<std::pair<int,int>,V> memo;
static V path(int n,int s){
  if(s<0||2*s+1>n||excepted(n,s)){ fprintf(stderr,"path(%d,%d) not covered\n",n,s); exit(1); }
  auto it=memo.find({n,s}); if(it!=memo.end()) return it->second;
  V r;
  if(s==0) r=zig(n);
  else if(n==2*s+1||n==2*s+2) r=rev(zig(n));
  else if(n<=4*s) r=insideout(path(n,(n-1)/2-s));
  else if(n==4*s+2) r=stackp(path(2*s+1,s),path(2*s+1,s));
  else { int m=2*s+1; if(n-m==4*s+1) m=2*s+2; r=stackp(path(m,s),path(n-m,s)); }
  memo[{n,s}]=r; return r;
}
// sums along the path are 0..n-2, places in each colour are 0..size-1, first end is s
static bool pathok(const V&p,int s){ int n=p.size(); if(p[0]!=s) return false;
  vector<char> a((n+1)/2,0),b(n/2,0),e(n,0);
  for(int i=0;i<n;i++){ vector<char>&c=(i%2)?b:a; if(p[i]<0||p[i]>=(int)c.size()||c[p[i]]++) return false; }
  for(int i=0;i+1<n;i++){ int t=p[i]+p[i+1]; if(t<0||t>n-2||e[t]++) return false; }
  return true; }
