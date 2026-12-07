// Independent top-block search (referee AO).  Usage:
//   tb m mode l1 l2 ... lk   (last leg = long leg A)
// mode 0: existence (prints SAT/UNSAT and node count)
// mode 1: enumerate all blocks, print each as lines "leg: ranks..." separated by "#"
// A top block at offset m: ranks 1..N (label = m+rank), legs are paths from centre;
// first edge length = label of first vertex; later edges = |rank diff|; lengths m+1..m+N once each;
// strictly decreasing outward.  We deal lengths L = m+N, m+N-1, ..., m+1 in that order: since lengths
// decrease outward, when length L is dealt its inner end is the current tip of its leg.
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m,K,N,mode; vector<int> len,cnt,tip; vector<char> used; vector<vector<int>> path;
long long nodes=0,found=0;
bool dfs(int L){
  nodes++;
  if(L<m+1){ found++;
    if(mode==1){ for(int i=0;i<K;i++){ for(int v:path[i]) printf("%d ",v); printf("|"); } printf("\n"); }
    return mode==0; }
  // open
  int v=L-m;
  if(v>=1 && v<=N && !used[v]){
    for(int i=0;i<K;i++) if(cnt[i]==0){
      bool dup=false; for(int j=0;j<i;j++) if(cnt[j]==0 && len[j]==len[i]) {dup=true;break;}
      if(dup) continue;
      used[v]=1; cnt[i]=1; int ot=tip[i]; tip[i]=v; path[i].push_back(v);
      if(dfs(L-1)) return true;
      path[i].pop_back(); tip[i]=ot; cnt[i]=0; used[v]=0;
    }
  }
  for(int i=0;i<K;i++) if(cnt[i]>0 && cnt[i]<len[i]){
    for(int sg=-1;sg<=1;sg+=2){ int w=tip[i]+sg*L; if(w<1||w>N||used[w]) continue;
      used[w]=1; cnt[i]++; int ot=tip[i]; tip[i]=w; path[i].push_back(w);
      if(dfs(L-1)) return true;
      path[i].pop_back(); tip[i]=ot; cnt[i]--; used[w]=0; }
  }
  return false;
}
int main(int argc,char**argv){
  m=atoi(argv[1]); mode=atoi(argv[2]); for(int i=3;i<argc;i++) len.push_back(atoi(argv[i]));
  K=len.size(); N=0; for(int l:len) N+=l; cnt.assign(K,0); tip.assign(K,0); used.assign(N+2,0); path.assign(K,{});
  bool r=dfs(m+N);
  if(mode==0) printf("%s nodes %lld\n", r?"SAT":"UNSAT", nodes); else printf("count %lld nodes %lld\n",found,nodes);
}
