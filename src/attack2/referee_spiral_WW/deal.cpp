// Independent exhaustive search for valid deals of spiders (L,T) with T=(2,1) or (2,2).
// Usage: ./deal K Lmin Lmax   (K=1: legs (L,2,1);  K=2: legs (L,2,2))
// Output per L: "L none" or "L deal <legs>" where each leg is the label sequence after the centre 0.
// Completeness: every valid deal is found because
//  * the leaf label a (K=1) / the 2-legs (u,v) are enumerated over ALL admissible values
//    (u in 1..m, v in 1..m, v!=u, |u-v|<u), all labels/lengths distinct;
//  * the lengths on the long leg are then FORCED: the remaining lengths, strictly decreasing outward,
//    so the sequence of lengths d_1>d_2>...>d_L is the remaining lengths in decreasing order;
//  * each step goes up or down by d_k from the current label; both are tried, all unused labels allowed.
// Nothing else is assumed (no zigzag assumption).
#include <bits/stdc++.h>
using namespace std;
int m, L;
bool usedLab[2048], usedLen[2048];
int dl[2048];           // long-leg lengths decreasing
int path[2048];
long long nodes;
bool dfs(int k, int p){
  if(k==L) return true;
  int d=dl[k];
  nodes++;
  int q=p+d;
  if(q<=m && !usedLab[q]){ usedLab[q]=1; path[k]=q; if(dfs(k+1,q)) return true; usedLab[q]=0; }
  q=p-d;
  if(q>=0 && !usedLab[q]){ usedLab[q]=1; path[k]=q; if(dfs(k+1,q)) return true; usedLab[q]=0; }
  return false;
}
// try to finish with the long leg, given that short legs already occupy labels/lengths
bool finish(){
  int c=0;
  for(int d=m; d>=1; d--) if(!usedLen[d]) dl[c++]=d;
  if(c!=L) return false;
  // quick necessary: first step goes 0 -> d_1 which must be unused label
  usedLab[0]=1;
  bool ok=dfs(0,0);
  return ok;
}
// separate checker, from the definition
bool check(int m, const vector<vector<int>>& legs){
  vector<int> lab(m+1,0), len(m+1,0); int cnt=1; lab[0]=1;
  for(auto&lg:legs){
    int prev=0, prevd=INT_MAX;
    for(int x:lg){
      if(x<0||x>m) return false;
      if(lab[x]) return false; lab[x]=1; cnt++;
      int d=abs(x-prev);
      if(d<1||d>m) return false;
      if(len[d]) return false; len[d]=1;
      if(!(d<prevd)) return false;
      prevd=d; prev=x;
    }
  }
  if(cnt!=m+1) return false;
  for(int d=1;d<=m;d++) if(!len[d]) return false;
  return true;
}
int main(int argc,char**argv){
  int K=atoi(argv[1]), lo=atoi(argv[2]), hi=atoi(argv[3]);
  for(L=lo; L<=hi; L++){
    int T = (K==1)?3:4;
    m=L+T;
    nodes=0;
    bool found=false; vector<vector<int>> legs;
    auto reset=[&](){ memset(usedLab,0,sizeof usedLab); memset(usedLen,0,sizeof usedLen); };
    if(K==1){
      for(int a=1;a<=m && !found;a++)
      for(int u=1;u<=m && !found;u++){ if(u==a) continue;
        for(int v=1;v<=m && !found;v++){
          if(v==u||v==a) continue;
          int d2=abs(u-v); if(!(d2<u)) continue;
          if(d2==a||d2==u) continue;
          reset();
          usedLab[0]=1; usedLab[a]=usedLab[u]=usedLab[v]=1;
          usedLen[a]=usedLen[u]=usedLen[d2]=1;
          if(finish()){
            found=true;
            legs.push_back(vector<int>(path,path+L)); legs.push_back({u,v}); legs.push_back({a});
          }
        }
      }
    } else {
      // 2-legs (u,v) and (u2,v2), u<u2 (legs are interchangeable); loops descending so deals appear early
      for(int u2=m;u2>=2 && !found;u2--)
      for(int u=u2-1;u>=1 && !found;u--)
      for(int v=m;v>=1 && !found;v--){
        if(v==u||v==u2) continue; int d2=abs(u-v); if(!(d2<u)) continue;
        for(int v2=m;v2>=1 && !found;v2--){
            if(v2==u2||v2==u||v2==v) continue;
            int e2=abs(u2-v2); if(!(e2<u2)) continue;
            // lengths u,d2,u2,e2 pairwise distinct
            if(u2==d2||e2==u||e2==d2||e2==u2) continue;
            reset();
            usedLab[0]=usedLab[u]=usedLab[v]=usedLab[u2]=usedLab[v2]=1;
            usedLen[u]=usedLen[d2]=usedLen[u2]=usedLen[e2]=1;
            if(finish()){
              found=true;
              legs.push_back(vector<int>(path,path+L)); legs.push_back({u,v}); legs.push_back({u2,v2});
            }
        }
      }
    }
    if(!found) printf("%d none nodes=%lld\n",L,nodes);
    else {
      bool ok=check(m,legs);
      printf("%d deal ok=%d",L,(int)ok);
      for(auto&lg:legs){ printf(" |"); for(int x:lg) printf(" %d",x); }
      printf("\n");
    }
    fflush(stdout);
  }
}
