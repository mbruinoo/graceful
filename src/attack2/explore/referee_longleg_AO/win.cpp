// Referee AO: independent implementation of the N-free window game of Lemma W.
// State: for each leg, (count, side, coordinate).  Depth d: open at top column d+m, or
// top tip column c -> bottom rank d-c, or bottom tip rank r -> top column d-r.  Prints largest depth covered.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
using namespace std;
int m,K; vector<int> cap_,cnt,side,crd; set<int> T,B; int best=-1000000; long long nodes=0; int CAP;
void rec(int d){
  nodes++; if(d-1>best) best=d-1; if(d>CAP) return;
  // open
  int c=d+m;
  if(c>=1 && !T.count(c)){
    for(int i=0;i<K;i++){ if(cnt[i]) continue;
      bool sym=false; for(int j=0;j<i;j++) if(!cnt[j] && cap_[j]==cap_[i]) sym=true; if(sym) continue;
      T.insert(c); cnt[i]=1; side[i]=0; crd[i]=c; rec(d+1); cnt[i]=0; T.erase(c); }
  }
  for(int i=0;i<K;i++){ if(!cnt[i] || cnt[i]>=cap_[i]) continue;
    int s0=side[i], c0=crd[i], nc=d-c0; if(nc<1) continue;
    set<int>& tgt = (s0==0)? B : T; if(tgt.count(nc)) continue;
    tgt.insert(nc); side[i]=1-s0; crd[i]=nc; cnt[i]++; rec(d+1); cnt[i]--; side[i]=s0; crd[i]=c0; tgt.erase(nc); }
}
int main(int argc,char**argv){ m=atoi(argv[1]); CAP=atoi(argv[2]);
  for(int i=3;i<argc;i++) cap_.push_back(atoi(argv[i])); cap_.push_back(1<<30); K=cap_.size();
  cnt.assign(K,0); side.assign(K,0); crd.assign(K,0); rec(1-m);
  if(best>=CAP) printf("open\n"); else printf("dmax=%d  => no block for N>=%d ; nodes %lld\n",best,2*best+m+1,nodes); }
