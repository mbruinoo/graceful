// Referee XX: exhaustive enumeration of all top blocks (length-2 legs) at offset m with k legs,
// written from the definition. For each block: Lemma N shape checks, zigzag-only bookkeeping,
// and search for a contained top block on a proper sub-interval [h+1,h+2j] (hole), h>=m.
// usage: ./enum m k   -> prints statistics
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
typedef unsigned long long u64;
int m,k,N; // values m+1..N, N=m+2k
std::vector<std::pair<int,int>> legs; // (u,v)
bool lab[200], num[200];
long long total=0, zigzagOnly=0, withHoleAbove=0, withHoleBottom=0, nShapeBad=0, nZbad=0;
int minHoleK=-1; long long printed=0;

void analyse(){
  total++;
  // Lemma N equality shape
  bool allzig=true; long long sumO=0;
  for(auto&l:legs){ if(l.first<l.second) allzig=false; sumO+=l.second; }
  if(k==2*m+1){
    // outer labels must be [m+1,3m+1], all zigzag
    bool ok=allzig; for(auto&l:legs) if(l.second>3*m+1) ok=false;
    if(!ok) nShapeBad++;
  }
  if(allzig){ zigzagOnly++; if((3*sumO)!=(long long)k*(2*m+2*k+1)) nZbad++; }
  // holes
  bool holeAbove=false, holeBottom=false;
  for(int h=m; h<N; h++) for(int j=1; h+2*j<=N; j++){
    if(h==m && j==k) continue;
    int lo=h+1, hi=h+2*j; int cnt=0; u64 L=0, Nm=0; bool bad=false;
    for(auto&l:legs){
      int u=l.first,v=l.second; bool iu=(u>=lo&&u<=hi), iv=(v>=lo&&v<=hi);
      if(iu&&iv){ cnt++; L|=1ULL<<(u-lo); L|=1ULL<<(v-lo); int x=abs(u-v);
        if(x<lo||x>hi){bad=true;break;} Nm|=1ULL<<(u-lo); Nm|=1ULL<<(x-lo);} }
    if(bad||cnt!=j) continue;
    u64 full=(2*j==64)?~0ULL:((1ULL<<(2*j))-1);
    if(L==full&&Nm==full){ if(h>m) holeAbove=true; else holeBottom=true;
      if(h>m && printed<3){ printed++; printf("  hole example m=%d k=%d h=%d j=%d :",m,k,h,j);
        for(auto&l:legs) printf(" (%d,%d)",l.first,l.second); printf("\n"); } }
  }
  if(holeAbove) withHoleAbove++;
  if(holeBottom) withHoleBottom++;
}

void rec(int w){
  while(w>m && lab[w]){ if(!num[w]) return; w--; }   // label used -> must be outer whose number role is fixed
  if(w==m){ analyse(); return; }
  // option A: w inner (sum leg): w = v + x, v<w label-free, x number-free, x>=m+1
  if(!num[w]){
    lab[w]=num[w]=true;
    for(int v=m+1; v<w; v++){ int x=w-v; if(x<m+1) continue; if(lab[v]||num[x]) continue;
      lab[v]=true; num[x]=true; legs.push_back({w,v}); rec(w-1); legs.pop_back(); lab[v]=false; num[x]=false; }
    lab[w]=num[w]=false;
  } else {
    // option B: w outer label of a difference leg w = u + x, x<u<w
    lab[w]=true;
    for(int u=w/2+1; u<w; u++){ int x=w-u; if(x<m+1||x>=u) continue; if(lab[u]||num[u]||num[x]) continue;
      lab[u]=num[u]=true; num[x]=true; legs.push_back({u,w}); rec(w-1); legs.pop_back(); lab[u]=num[u]=false; num[x]=false; }
    lab[w]=false;
  }
}
int main(int argc,char**argv){
  m=atoi(argv[1]); k=atoi(argv[2]); N=m+2*k;
  rec(N);
  printf("m=%d k=%d blocks=%lld zigzagOnly=%lld Zviol=%lld NshapeViol=%lld holeAbove=%lld holeBottom=%lld  3|k(2m+2k+1)=%d\n",
    m,k,total,zigzagOnly,nZbad,nShapeBad,withHoleAbove,withHoleBottom,(int)((long long)k*(2*m+2*k+1)%3==0));
}
