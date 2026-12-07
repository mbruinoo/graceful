// Referee AJ: independent exhaustive search for top blocks.
// Usage: blk m l1 l2 ... lk   -> prints a block or "NONE" (and node count).
// Definition: legs from centre 0, labels exactly m+1..m+N once, lengths |x_{j-1}-x_j| exactly m+1..m+N once,
// lengths strictly decreasing outward on each leg.
// Method: lengths are dealt from largest to smallest; since a leg's lengths decrease outward, the next length a
// leg receives is always attached at its current outer end.  Identical unstarted legs are symmetry-broken.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
int m,k,N; vector<int> len, placed, endv; vector<vector<int>> path; vector<char> used; long long nodes=0; long long LIM=-1;
bool rec(int L){ // place length L (descending); done when L==m
  if(L==m) return true;
  if(LIM>0 && nodes>LIM) return false;
  nodes++;
  for(int i=0;i<k;i++){
    if(placed[i]==len[i]) continue;
    if(placed[i]==0){ bool dup=false; for(int j=0;j<i;j++) if(len[j]==len[i]&&placed[j]==0){dup=true;break;} if(dup) continue; }
    int e=endv[i];
    for(int s=-1;s<=1;s+=2){ int v=e+s*L; if(v<m+1||v>m+N||used[v]) continue;
      // a leg of length 1 remaining-edge? fine. Prune: if leg would still need edges but L-1 too small: need remaining edges <= L-1-m
      if(len[i]-placed[i]-1 > L-1-m) continue;
      used[v]=1; int oe=endv[i]; endv[i]=v; placed[i]++; path[i].push_back(v);
      if(rec(L-1)) return true;
      path[i].pop_back(); placed[i]--; endv[i]=oe; used[v]=0;
      if(placed[i]==0 && e==0 && v-e==L && s==-1) {}
    }
  }
  return false;
}
int main(int argc,char**argv){
  m=atoi(argv[1]); for(int i=2;i<argc;i++){ if(argv[i][0]=='-'){LIM=atoll(argv[i]+1);continue;} len.push_back(atoi(argv[i])); }
  k=len.size(); N=0; for(int x:len)N+=x; placed.assign(k,0); endv.assign(k,0); path.assign(k,{}); used.assign(m+N+2,0);
  bool ok=rec(m+N);
  if(LIM>0 && nodes>LIM && !ok){ printf("TIMEOUT nodes=%lld\n",nodes); return 0; }
  if(!ok){ printf("NONE nodes=%lld\n",nodes); return 0; }
  // independent re-check
  vector<int> lab(m+N+2,0), lg(m+N+2,0);
  for(int i=0;i<k;i++){ int prev=0, pl=1<<30; for(int x:path[i]){ int d=abs(x-prev); if(x<m+1||x>m+N||lab[x]++||d<m+1||d>m+N||lg[d]++||d>=pl){printf("CHECKFAIL\n");return 1;} pl=d; prev=x;} if((int)path[i].size()!=len[i]){printf("CHECKFAIL\n");return 1;} }
  printf("BLOCK nodes=%lld",nodes); for(int i=0;i<k;i++){printf(" (");for(size_t j=0;j<path[i].size();j++)printf(j?",%d":"%d",path[i][j]);printf(")");} printf("\n");
}
