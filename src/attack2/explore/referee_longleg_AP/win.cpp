// Own implementation of the "window game" of REPORT.md section 3, from its verbal description.
// usage: win m target_dmax l1 ... lk (a length 0 means: unlimited long leg)
// Finds whether a play covers depth target+1 (depths 1-m .. target+1 each get one move).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef __uint128_t U;
int m, K; vector<int> len; int target; long long nodes=0;
struct Leg{ bool open; int side; int val; int rem; }; // side 0: tip at top column val; 1: tip at bottom rank val
vector<Leg> legs;
unordered_set<u64> dead;
static u64 H(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; x*=0xc4ceb9d1e75b8ce5ULL; x^=x>>33; return x;}
u64 key(int d,U top,U bot){
  vector<array<int,4>> v;
  for(size_t i=0;i<legs.size();i++){ auto&g=legs[i]; if(g.open) v.push_back({1,g.side,g.val,g.rem}); else v.push_back({0,len[i],0,0}); }
  sort(v.begin(),v.end());
  u64 h=H(d+777); h=H(h^(u64)top^H((u64)(top>>64))); h=H(h^(u64)bot*31^H((u64)(bot>>64)+5));
  for(auto&a:v) for(int x:a) h=H(h*1000003ULL+x+10);
  return h;
}
bool rec(int d,U top,U bot){
  if(d>target+1) return true;
  nodes++;
  u64 k=key(d,top,bot); if(dead.count(k)) return false;
  set<int> tl;
  for(size_t i=0;i<legs.size();i++){
    Leg&g=legs[i];
    if(!g.open){
      if(tl.count(len[i])) continue; tl.insert(len[i]);
      int c=d+m; if(c<1||((top>>c)&1)) continue;
      Leg sv=g; g.open=true; g.side=0; g.val=c; g.rem=(len[i]==0?1000:len[i]-1);
      bool r=rec(d+1,top|((U)1<<c),bot); g=sv; if(r) return true;
    } else if(g.rem>0){
      Leg sv=g;
      if(g.side==0){ int r=d-g.val; if(r>=1&&!((bot>>r)&1)){ g.side=1; g.val=r; g.rem--; bool ok=rec(d+1,top,bot|((U)1<<r)); g=sv; if(ok) return true; } }
      else { int c=d-g.val; if(c>=1&&!((top>>c)&1)){ g.side=0; g.val=c; g.rem--; bool ok=rec(d+1,top|((U)1<<c),bot); g=sv; if(ok) return true; } }
    }
  }
  dead.insert(k); return false;
}
int main(int argc,char**argv){
  m=atoi(argv[1]); target=atoi(argv[2]); for(int i=3;i<argc;i++) len.push_back(atoi(argv[i]));
  legs.assign(len.size(),Leg{false,0,0,0});
  bool r=rec(1-m,0,0);
  printf("m=%d legs=",m); for(int x:len) printf("%d ",x); printf("target dmax=%d : play covering depth %d %s  (nodes %lld)\n",target,target+1,r?"EXISTS":"does not exist",nodes);
}
