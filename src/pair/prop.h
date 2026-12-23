// prop.h : rule P(k): from both ends of the list of sums, place every forced arc (one choice, twin leaves counted once);
// branch on at most k unforced choices; reject when some sum has no choice or the balance rule fails with all placed
// nodes pinned.  P(infinity) is the exact answer.
#pragma once
#include "core.h"
struct Prop:Solver{ using Solver::Solver; long long work=0;
  bool go(int k){ work++; while(true){ if(!balance()) return false; int lo=0,hi=n-2; while(lo<=hi&&used[lo])lo++; if(lo>hi) return true; while(used[hi])hi--;
      vector<Opt> A,B; opts(lo,A,1000000); if(A.empty()) return false; opts(hi,B,1000000); if(B.empty()) return false;
      vector<Opt>&C=(A.size()<=B.size())?A:B; if(C.size()==1){ auto o=C[0]; put(o.u,o.p); if(o.v>=0){ if(!can(o.v,o.q)) return false; put(o.v,o.q);} continue; } // forced (state is discarded by caller)
      if(k==0) return Bal::ok(T,pos);
      vector<int> save=pos; for(auto&o:C){ put(o.u,o.p); bool g; if(o.v>=0&&!can(o.v,o.q)) g=false; else { if(o.v>=0) put(o.v,o.q); g=go(k-1);} restore(save); if(g) return true; } return false; } }
  void restore(const vector<int>&save){ for(int v=0;v<n;v++) if(pos[v]>=0&&save[v]<0) take(v); }
  bool allow(const vector<int>&pin,int k){ clear(); for(int v=0;v<n;v++) if(pin[v]>=0){ if(!can(v,pin[v])) return false; put(v,pin[v]); } return go(k); } };
