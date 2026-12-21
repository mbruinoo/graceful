// target.cpp: one tree, every graceful line of it, which are reachable from one edge by T2 + N, and the moves used.
// usage: ./target "EDGES" [opts]      EDGES like "0-1 1-2 ..." (vertices 0..n-1, n <= 16)
//   env MAXD=d : only N moves with D <= d;  env ONLYN=1 : report every N move on every reachable chain
// Output: number of graceful lines (up to mirror), reachable ones, the least number of N moves, and for every N move that
// lies on some chain with the least number of N moves: size m at the move, D, k, the two tree vertices and their parents.
#include "core.h"
int n; vector<pair<int,int>> TE; vector<vector<int>> TA;
// line state for this tree: label[v] = slot of tree vertex v, or -1 if absent
typedef unsigned long long Key; // set of present vertices + slots: encode as string key
map<string,int> memo;   // key -> least N count to reach, or 99 if unreachable
int MAXD=99;
string keyOf(const vector<int>&lab){ // lines up to mirror, with vertex identity
  int m=0; for(int x:lab) if(x>=0) m++; string a,b; for(int x:lab){ a+=char(x<0?'.':'a'+x); b+=char(x<0?'.':'a'+(m-1-x)); } return min(a,b); }
bool gracefulLab(const vector<int>&lab,int m){ vector<int> c(m+1,0); for(auto&e:TE){ if(lab[e.first]<0||lab[e.second]<0) continue; int L=abs(lab[e.first]-lab[e.second]); if(L<1||L>=m||c[L]) return false; c[L]=1; } return true; }
int countPresent(const vector<int>&lab){ int m=0; for(int x:lab) if(x>=0) m++; return m; }
bool isLeafIn(const vector<int>&lab,int v){ int d=0; for(int y:TA[v]) if(lab[y]>=0) d++; return d==1; }
vector<int> peel(const vector<int>&lab,int v){ vector<int> r=lab; int s=lab[v]; r[v]=-1; for(auto&x:r) if(x>s) x--; return r; }
struct NM { int m,D,k,l1,p1,l2,p2,diam; };
vector<NM> usedN;
// least number of N moves to build this labelled line from an edge; -1 if impossible
int solve(const vector<int>&lab){
  int m=countPresent(lab); if(m==2) return 0;
  string key=keyOf(lab); auto it=memo.find(key); if(it!=memo.end()) return it->second;
  int best=99;
  // T2 reverse: peel a leaf, result graceful (then the insert was a T2 insert)
  for(int v=0;v<n;v++) if(lab[v]>=0 && isLeafIn(lab,v)){ auto r=peel(lab,v); if(gracefulLab(r,m-1)){ int s=solve(r); if(s>=0) best=min(best,s); } }
  // N reverse: peel l2 then l1; the remaining line graceful; check the forward generator reproduces this move
  for(int l2=0;l2<n;l2++) if(lab[l2]>=0 && isLeafIn(lab,l2)){
    auto r1=peel(lab,l2);
    for(int l1=0;l1<n;l1++) if(l1!=l2 && r1[l1]>=0 && isLeafIn(r1,l1)){
      auto r2=peel(r1,l1); if(!gracefulLab(r2,m-2)) continue;
      // forward check: from r2, insert l1 at its slot in r1 (gap = r1[l1]) on its parent, then l2 at gap lab[l2]
      int p1=-1; for(int y:TA[l1]) if(r1[y]>=0) p1=y; int p2=-1; for(int y:TA[l2]) if(lab[y]>=0) p2=y;
      int g1=r1[l1], g2=lab[l2]; int mm=m-2;
      int k=0; for(auto&e:TE){ if(r2[e.first]<0||r2[e.second]<0) continue; int a=min(r2[e.first],r2[e.second]), b=max(r2[e.first],r2[e.second]); if(a<g1 && g1<=b) k++; }
      int D=mm-1-k; if(D<1 || abs(r1[p1]-g1)!=D) continue;
      bool sorted=true; for(auto&e:TE){ if(r2[e.first]<0||r2[e.second]<0) continue; int a=min(r2[e.first],r2[e.second]), b=max(r2[e.first],r2[e.second]); if(a<g1 && g1<=b && b-a < mm-k) sorted=false; }
      if(!sorted) continue; if(abs(lab[p2]-g2)!=D+2) continue; if(D>MAXD) continue;
      int s=solve(r2); if(s>=0) best=min(best,s+1);
    }
  }
  int res = best==99? -1 : best; memo[key]=res; return res;
}
// collect N moves lying on optimal chains
set<string> seen;
void collect(const vector<int>&lab,int target){
  int m=countPresent(lab); if(m==2) return; string key=keyOf(lab); if(seen.count(key)) return; seen.insert(key);
  for(int v=0;v<n;v++) if(lab[v]>=0 && isLeafIn(lab,v)){ auto r=peel(lab,v); if(gracefulLab(r,m-1)){ int s=solve(r); if(s>=0 && s==target) collect(r,target); } }
  for(int l2=0;l2<n;l2++) if(lab[l2]>=0 && isLeafIn(lab,l2)){
    auto r1=peel(lab,l2);
    for(int l1=0;l1<n;l1++) if(l1!=l2 && r1[l1]>=0 && isLeafIn(r1,l1)){
      auto r2=peel(r1,l1); if(!gracefulLab(r2,m-2)) continue;
      int p1=-1; for(int y:TA[l1]) if(r1[y]>=0) p1=y; int p2=-1; for(int y:TA[l2]) if(lab[y]>=0) p2=y;
      int g1=r1[l1], g2=lab[l2]; int mm=m-2; int k=0; bool sorted=true;
      for(auto&e:TE){ if(r2[e.first]<0||r2[e.second]<0) continue; int a=min(r2[e.first],r2[e.second]), b=max(r2[e.first],r2[e.second]); if(a<g1 && g1<=b){k++;} }
      int D=mm-1-k; if(D<1 || abs(r1[p1]-g1)!=D) continue;
      for(auto&e:TE){ if(r2[e.first]<0||r2[e.second]<0) continue; int a=min(r2[e.first],r2[e.second]), b=max(r2[e.first],r2[e.second]); if(a<g1 && g1<=b && b-a < mm-k) sorted=false; }
      if(!sorted || abs(lab[p2]-g2)!=D+2 || D>MAXD) continue;
      int s=solve(r2); if(s>=0 && s+1==target){
        // is {l1,l2} a diametral pair of the tree present after the move?
        auto bfs=[&](int src){ vector<int> d(n,-1); d[src]=0; vector<int> q={src}; for(size_t i=0;i<q.size();i++) for(int y:TA[q[i]]) if(lab[y]>=0&&d[y]<0){d[y]=d[q[i]]+1;q.push_back(y);} return d; };
        auto da=bfs(l1); int far=l1; for(int v=0;v<n;v++) if(da[v]>da[far]) far=v; auto df=bfs(far); int dm=*max_element(df.begin(),df.end());
        usedN.push_back({mm,D,k,l1,p1,l2,p2,(int)(da[l2]==dm)}); collect(r2,target-1); }
    }
  }
}
int main(int argc,char**argv){
  if(getenv("MAXD")) MAXD=atoi(getenv("MAXD"));
  string s=argv[1]; for(char&c:s) if(c=='-'||c==',') c=' '; stringstream ss(s); int a,b; n=0; while(ss>>a>>b){ TE.push_back({a,b}); n=max(n,max(a,b)+1); }
  TA.assign(n,{}); for(auto&e:TE){ TA[e.first].push_back(e.second); TA[e.second].push_back(e.first); }
  // all graceful labelings by placing lengths n-1..1 (vertex labels = slots)
  vector<vector<int>> labs; vector<int> lab(n,-1), used(n,0);
  // backtracking: assign labels to vertices in BFS order checking distinct edge lengths
  vector<int> order; { vector<int> vis(n,0); order.push_back(0); vis[0]=1; for(size_t i=0;i<order.size();i++) for(int y:TA[order[i]]) if(!vis[y]){vis[y]=1; order.push_back(y);} }
  vector<int> lenUsed(n,0);
  function<void(int)> rec=[&](int i){ if(i==n){ // keep one of each mirror pair
      vector<int> mir(n); for(int v=0;v<n;v++) mir[v]=n-1-lab[v]; if(lab<mir) labs.push_back(lab); else if(lab==mir) labs.push_back(lab); return; }
    int v=order[i]; int par=-1; for(int y:TA[v]) if(lab[y]>=0) par=y;
    for(int x=0;x<n;x++) if(!used[x]){ if(par>=0){ int L=abs(x-lab[par]); if(L==0||lenUsed[L]) continue; lenUsed[L]=1; } used[x]=1; lab[v]=x; rec(i+1); lab[v]=-1; used[x]=0; if(par>=0) lenUsed[abs(x-lab[par])]=0; } };
  rec(0);
  int reach=0, best=99; vector<int> bestN;
  for(auto&L:labs){ int s=solve(L); if(s>=0){ reach++; best=min(best,s);} }
  printf("tree n=%d graceful lines (up to mirror) %zu reachable %d least N moves %d\n",n,labs.size(),reach,best==99?-1:best);
  { set<int> endAll, endReach; for(auto&L:labs) for(int v=0;v<n;v++) if(L[v]==0||L[v]==n-1){ endAll.insert(v); if(solve(L)>=0) endReach.insert(v); }
    printf("vertices on an end slot: of some graceful line:"); for(int v:endAll) printf(" %d",v); printf(" | of some reachable line:"); for(int v:endReach) printf(" %d",v); printf("\n"); }
  if(best<99){ for(auto&L:labs) if(solve(L)==best) collect(L,best);
    map<string,int> hist; for(auto&u:usedN){ char buf[200]; string rel = u.p1==u.p2? "siblings" : (u.p2==u.l1? "l2-on-l1":"different-parents");
      sprintf(buf,"m=%d D=%d k=%d l1=%d(par %d) l2=%d(par %d) %s",u.m,u.D,u.k,u.l1,u.p1,u.l2,u.p2,rel.c_str()); hist[buf]++; }
    printf("distinct N moves on chains with the least number of N moves: %zu\n",hist.size());
    if(getenv("VERBOSE")) for(auto&pr:hist) printf("  %s   x%d\n",pr.first.c_str(),pr.second);
    // summaries: tree distance l1-l2, relation, D, size m, unordered vertex pair
    vector<vector<int>> dist(n,vector<int>(n,-1)); for(int s0=0;s0<n;s0++){ dist[s0][s0]=0; vector<int> q={s0}; for(size_t i=0;i<q.size();i++) for(int y:TA[q[i]]) if(dist[s0][y]<0){dist[s0][y]=dist[s0][q[i]]+1; q.push_back(y);} }
    map<int,int> hd, hD, hm; map<string,int> hrel; map<pair<int,int>,int> hpair; set<string> uniq;
    for(auto&u:usedN){ char buf[100]; sprintf(buf,"%d %d %d %d %d %d %d",u.m,u.D,u.k,u.l1,u.p1,u.l2,u.p2); if(uniq.count(buf)) continue; uniq.insert(buf);
      hd[dist[u.l1][u.l2]]++; hD[u.D]++; hm[u.m]++; hrel[u.p1==u.p2?"siblings":(u.p2==u.l1?"l2-on-l1":"different-parents")]++; hrel[u.diam?"  [diametral]":"  [not diametral]"]++; hpair[{min(u.l1,u.l2),max(u.l1,u.l2)}]++; }
    printf("  relation:"); for(auto&p:hrel) printf(" %s %d",p.first.c_str(),p.second); printf("\n");
    printf("  tree distance l1-l2:"); for(auto&p:hd) printf(" %d:%d",p.first,p.second); printf("\n");
    printf("  D:"); for(auto&p:hD) printf(" %d:%d",p.first,p.second); printf("   size m before the move:"); for(auto&p:hm) printf(" %d:%d",p.first,p.second); printf("\n");
    printf("  vertex pairs {l1,l2}:"); for(auto&p:hpair) printf(" {%d,%d}:%d",p.first.first,p.first.second,p.second); printf("\n");
  }
}
