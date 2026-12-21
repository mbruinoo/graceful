// linepeel.cpp: line form of the last-leaf statement (no chains).
// For every tree T (stdin, one per line "u v u v ...", from ../gentrees.py N) and every leaf x of T:
//   S(x): some graceful line of T from which x peels alone (T1);
//   if not: which leaves y peel together with x (T4, any legal two-leaf peel) and which as an N pair
//   (the near-miss move of src/bandfix, either leaf first, as in src/pairrule/target.cpp).
// Phase 1: random restarts of a randomised DFS over graceful labellings (budget LINES1);
// Phase 2 (only if some leaf orbit is unresolved): full enumeration of the tree's graceful labellings.
// usage: python3 ../gentrees.py N | ./linepeel N        env LINES1 (default 20000), VERB=1 lists every failing leaf
#include <bits/stdc++.h>
using namespace std;
int n; vector<vector<int>> A; vector<int> par0, order0; vector<int> lab; vector<char> usedL, usedD;
vector<int> leaves, leafPar; vector<string> orb; mt19937 rng(12345);
static string encR(int r,int p){ vector<string> c; for(int y:A[r]) if(y!=p) c.push_back(encR(y,r)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")"; }
// T1 single peel of leaf x in the current labelling
bool single(int x,int px){ int s=lab[x], d=abs(s-lab[px]);
  for(int u=0;u<n;u++) for(int w:A[u]) if(u<w && !(u==x||w==x)){ int a=min(lab[u],lab[w]), b=max(lab[u],lab[w]); int v=b-a; bool over = a<s && s<b; if((v>d)!=over) return false; }
  return true; }
// two-leaf peel (T4 via direct check: remove both, close up, graceful?) ; returns 1 if T4-legal, 2 if also an N move
int pairPeel(int x,int px,int y,int py){
  int sx=lab[x], sy=lab[y]; vector<char> c(n,0);
  auto sh=[&](int s){ return s - (s>sx) - (s>sy); };
  for(int u=0;u<n;u++) for(int w:A[u]) if(u<w && u!=x&&w!=x&&u!=y&&w!=y){ int v=abs(sh(lab[u])-sh(lab[w])); if(v<1||v>n-3||c[v]) return 0; c[v]=1; }
  // N check, both orders: l2 last. r1 = line without l2; l1 at gap g1 = its slot in r1; r2 = without both (m = n-2 dots)
  for(int o=0;o<2;o++){ int l1=o?y:x, p1=o?py:px, l2=o?x:y, p2=o?px:py;
    int s2=lab[l2]; auto r1=[&](int s){ return s-(s>s2); }; int g1=r1(lab[l1]); int s1r=lab[l1];
    auto r2=[&](int s){ return s-(s>s2)-(s>s1r); };
    int mm=n-2, k=0; bool sorted=true;
    for(int u=0;u<n;u++) for(int w:A[u]) if(u<w && u!=x&&w!=x&&u!=y&&w!=y){ int a=min(r2(lab[u]),r2(lab[w])), b=max(r2(lab[u]),r2(lab[w])); if(a<g1 && g1<=b){ k++; if(b-a < mm-k) {} } }
    for(int u=0;u<n;u++) for(int w:A[u]) if(u<w && u!=x&&w!=x&&u!=y&&w!=y){ int a=min(r2(lab[u]),r2(lab[w])), b=max(r2(lab[u]),r2(lab[w])); if(a<g1 && g1<=b && b-a < mm-k) sorted=false; }
    int D=mm-1-k; if(D<1||!sorted) continue; if(abs(r1(lab[p1])-g1)!=D) continue; if(abs(lab[p2]-s2)!=D+2) continue;
    return 2; }
  return 1; }
// state of the search for one tree
vector<char> res;            // per leaf index: single peel found
vector<vector<char>> pT4, pN; // per leaf index, partner leaf index
bool phase2=false; long linesSeen=0, budget=0; bool stopAll=false;
long chk=0, chkBad=0; bool CHECK=false;
bool directSingle(int x){ int sx=lab[x]; vector<char> c(n,0); for(int u=0;u<n;u++) for(int w:A[u]) if(u<w&&u!=x&&w!=x){ int v=abs((lab[u]-(lab[u]>sx))-(lab[w]-(lab[w]>sx))); if(v<1||v>n-2||c[v]) return false; c[v]=1;} return true; }
void visit(){ linesSeen++;
  if(CHECK){ for(size_t i=0;i<leaves.size();i++){ chk++; if(single(leaves[i],leafPar[i])!=directSingle(leaves[i])) chkBad++; } }
  bool any=false;
  for(size_t i=0;i<leaves.size();i++) if(!res[i] && single(leaves[i],leafPar[i])){ res[i]=1; }
  for(size_t i=0;i<leaves.size();i++) if(!res[i]) any=true;
  if(!any){ stopAll=true; return; }
  if(phase2){ for(size_t i=0;i<leaves.size();i++) if(!res[i]) for(size_t j=0;j<leaves.size();j++) if(j!=i && !pN[i][j]){
        int r=pairPeel(leaves[i],leafPar[i],leaves[j],leafPar[j]); if(r>=1) pT4[i][j]=1; if(r==2) pN[i][j]=1; } }
  if(!phase2 && linesSeen>=budget) stopAll=true; }
vector<int> perm;
void rec(int i){ if(stopAll) return; if(i==n){ visit(); return; }
  int v=order0[i], p=par0[v];
  for(int t=0;t<n && !stopAll;t++){ int L=perm[t]; if(usedL[L]) continue; int d=abs(L-lab[p]); if(usedD[d]) continue;
    usedL[L]=1; usedD[d]=1; lab[v]=L; rec(i+1); lab[v]=-1; usedL[L]=0; usedD[d]=0; } }
int main(int argc,char**argv){
  n=atoi(argv[1]); long B1 = getenv("LINES1")? atol(getenv("LINES1")) : 20000; bool verb=getenv("VERB")!=nullptr; CHECK=getenv("CHECK")!=nullptr;
  string line; long trees=0, treesAllSingle=0, failLeaves=0, failLeafOrbits=0, failTrees=0, failNoT4=0, failNoN=0;
  map<string,long> stat;
  while(getline(cin,line)){ if(line.empty()) continue; stringstream ss(line); A.assign(n,{}); int a,b; while(ss>>a>>b){A[a].push_back(b);A[b].push_back(a);} trees++;
    leaves.clear(); leafPar.clear(); for(int v=0;v<n;v++) if(A[v].size()==1){ leaves.push_back(v); leafPar.push_back(A[v][0]); }
    orb.assign(n,""); for(int v=0;v<n;v++) orb[v]=encR(v,-1);
    // root at a vertex of max degree, BFS order (leaves late)
    int root=0; for(int v=0;v<n;v++) if(A[v].size()>A[root].size()) root=v;
    order0.clear(); par0.assign(n,-1); { vector<char> vis(n,0); order0.push_back(root); vis[root]=1; for(size_t i=0;i<order0.size();i++) for(int y:A[order0[i]]) if(!vis[y]){vis[y]=1; par0[y]=order0[i]; order0.push_back(y);} }
    res.assign(leaves.size(),0); pT4.assign(leaves.size(),vector<char>(leaves.size(),0)); pN=pT4;
    // phase 1: random restarts
    phase2=false; stopAll=false; perm.resize(n); lab.assign(n,-1); usedL.assign(n,0); usedD.assign(n,0);
    for(int r=0;r<200 && !stopAll;r++){ iota(perm.begin(),perm.end(),0); shuffle(perm.begin(),perm.end(),rng);
      budget = B1/200*(r+1); linesSeen = B1/200*r; // each restart gets a slice
      for(int L0=0;L0<n && !stopAll;L0++){ int L=perm[L0]; lab[root]=L; usedL[L]=1; rec(1); usedL[L]=0; lab[root]=-1; }
      bool any=false; for(auto c:res) if(!c) any=true; if(!any) break; stopAll=false; }
    bool any=false; for(auto c:res) if(!c) any=true;
    if(any){ // phase 2: full enumeration
      phase2=true; stopAll=false; iota(perm.begin(),perm.end(),0); linesSeen=0;
      for(int L=0;L<n && !stopAll;L++){ lab[root]=L; usedL[L]=1; rec(1); usedL[L]=0; lab[root]=-1; } }
    any=false; for(auto c:res) if(!c) any=true;
    if(!any){ treesAllSingle++; continue; }
    failTrees++;
    // distances
    vector<vector<int>> dist(n,vector<int>(n,-1)); for(int s=0;s<n;s++){ dist[s][s]=0; vector<int> q={s}; for(size_t i=0;i<q.size();i++) for(int y:A[q[i]]) if(dist[s][y]<0){dist[s][y]=dist[s][q[i]]+1;q.push_back(y);} }
    set<string> doneOrb;
    for(size_t i=0;i<leaves.size();i++) if(!res[i]){ failLeaves++; if(doneOrb.count(orb[leaves[i]])) continue; doneOrb.insert(orb[leaves[i]]); failLeafOrbits++;
      int x=leaves[i]; int far=0; for(size_t j=0;j<leaves.size();j++) far=max(far,dist[x][leaves[j]]);
      bool anyT4=false, anyN=false, farN=false, farT4=false; string ps;
      for(size_t j=0;j<leaves.size();j++){ if(pT4[i][j]) anyT4=true; if(pN[i][j]) anyN=true; int y=leaves[j];
        if(dist[x][y]==far){ if(pN[i][j]) farN=true; if(pT4[i][j]) farT4=true; }
        if(pT4[i][j]) { ps += " y="+to_string(y)+"(d"+to_string(dist[x][y])+(leafPar[i]==leafPar[j]?",sib":"")+(pN[i][j]?",N":",T4only")+")"; } }
      if(!anyT4) failNoT4++; if(!anyN) failNoN++;
      stat[string("farthest leaf works as N: ")+(farN?"yes":"no")]++;
      stat[string("farthest leaf works as T4: ")+(farT4?"yes":"no")]++;
      if(verb){ printf("FAIL n=%d tree:",n); for(int u=0;u<n;u++) for(int w:A[u]) if(u<w) printf(" %d-%d",u,w); printf(" | x=%d (par %d, deg par %zu) far=%d |%s\n",x,leafPar[i],A[leafPar[i]].size(),far,ps.c_str()); }
    }
  }
  printf("n=%d trees %ld | every leaf peels alone from some graceful line: %ld | trees with a leaf that never peels alone: %ld (leaf orbits %ld, leaves %ld) | of those orbits: no T4 partner %ld, no N partner %ld\n",
    n,trees,treesAllSingle,failTrees,failLeafOrbits,failLeaves,failNoT4,failNoN);
  if(CHECK) printf("  T1 check: %ld leaf tests, %ld disagreements\n",chk,chkBad);
  for(auto&p:stat) printf("  %s %ld\n",p.first.c_str(),p.second);
}
