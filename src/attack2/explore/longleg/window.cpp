// Window search (N-free). Legs: one long leg (length unbounded) + short legs l1 l2 ... at offset m.
// Coordinates: a top vertex is its column c (label = m+N+1-c), a bottom vertex its rank r (label = m+r).
// Depth d = N+1-length. Depths are dealt in order d = 1-m, 2-m, ...; at depth d one of:
//   open an unopened leg: first label at top column d+m;
//   extend an open leg whose tip is top column c: new tip bottom rank d-c (>=1);
//   extend an open leg whose tip is bottom rank r: new tip top column d-r (>=1).
// For N >= 2(dmax+m) every real top block restricted to depths <= dmax is such a window assignment (see report),
// so if no branch gets past depth dmax, there is no top block for any N >= 2(dmax+m).
// Usage: window m cap l1 l2 ...   prints the largest depth any branch completes (or "open" if it reaches cap).
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m,K,cap; vector<int> tgt,cur,tipSide,tipPos; vector<char> usedT,usedB; int best=-1000; long long nodes=0; bool hitcap=false;
void go(int d){
  nodes++;
  if(d-1>best) best=d-1;           // depths up to d-1 are covered
  if(d>cap){ hitcap=true; return; }
  // open: leg 0 is the long leg; equal short targets interchangeable
  int c=d+m;
  if(c>=1 && !usedT[c]){
    int lastT=-1;
    for(int i=0;i<K;i++) if(cur[i]==0 && (i==0 || tgt[i]!=lastT)){ if(i>0) lastT=tgt[i];
      usedT[c]=1; cur[i]=1; tipSide[i]=0; tipPos[i]=c; go(d+1); cur[i]=0; usedT[c]=0; if(hitcap) return; }
  }
  for(int i=0;i<K;i++) if(cur[i]>0 && (i==0 || cur[i]<tgt[i])){
    int os=tipSide[i], op=tipPos[i], np=d-op;
    if(np<1) continue;
    if(os==0){ if(usedB[np]) continue; usedB[np]=1; tipSide[i]=1; }
    else     { if(usedT[np]) continue; usedT[np]=1; tipSide[i]=0; }
    tipPos[i]=np; cur[i]++; go(d+1); cur[i]--; tipPos[i]=op; tipSide[i]=os;
    if(os==0) usedB[np]=0; else usedT[np]=0;
    if(hitcap) return;
  }
}
int main(int argc,char**argv){
  m=atoi(argv[1]); cap=atoi(argv[2]); tgt.push_back(1<<30); for(int i=3;i<argc;i++) tgt.push_back(atoi(argv[i]));
  K=tgt.size(); cur.assign(K,0); tipSide.assign(K,0); tipPos.assign(K,0); usedT.assign(2*cap+m+5,0); usedB.assign(2*cap+m+5,0);
  go(1-m);
  if(hitcap) printf("open (a branch reaches depth cap %d) nodes %lld\n",cap,nodes);
  else printf("closed: no branch covers depth %d; dmax=%d; no block for N >= %d; nodes %lld\n",best+1,best,2*best+m+1,nodes);
}
