// ytab.cpp: the family Y(p,q): centre c with a leg c-u-w-x (three edges) and two neighbours A, B carrying p and q
// leaves. n = p+q+6. It is the worst case found for "x is the last insert" in both forms (see WRITEUP).
// For each (p,q): graceful lines up to permutations of the leaves of A and of B (leaves in increasing slot order) and
// mirror; how many let x peel alone (T1); whether x can peel from an END slot (bracket n-1, i.e. w on an end slot of
// a line of Y-x); the longest run of single peels after x (depth, n-2 = a T2-only chain ending with x).
// usage: ./ytab PMAX [QMAX]     env SHOW=k prints k lines where x peels (slots of c u w x A B | A-leaves | B-leaves)
#include <bits/stdc++.h>
using namespace std;
int n,p,q; vector<vector<int>> A; vector<int> lab, used, lenUsed, order, parent; vector<int> cnt; long lines, xpeel, xend; int bestDepth; int SHOW=0, shown;
int C=0,U=1,W=2,X=3,VA=4,VB=5;
bool peelableIn(const vector<int>&sl,const vector<char>&pres,int x){ int px=-1,deg=0; for(int y:A[x]) if(pres[y]){deg++;px=y;} if(deg!=1) return false;
  int s=sl[x], d=abs(s-sl[px]); for(int u=0;u<n;u++) if(pres[u]&&u!=x) for(int w:A[u]) if(u<w&&pres[w]&&w!=x){ int a=min(sl[u],sl[w]),b=max(sl[u],sl[w]); if((b-a>d)!=(a<s&&s<b)) return false; } return true; }
map<pair<vector<int>,vector<char>>,int> memo;
int more(vector<int> sl, vector<char> pres, int nn){ if(nn<=2) return 0; auto key=make_pair(sl,pres); auto it=memo.find(key); if(it!=memo.end()) return it->second; int r=0;
  for(int x=0;x<n && r<nn-2;x++) if(pres[x] && peelableIn(sl,pres,x)){ auto s2=sl; auto p2=pres; p2[x]=0; for(int u=0;u<n;u++) if(p2[u]&&s2[u]>sl[x]) s2[u]--; r=max(r,1+more(s2,p2,nn-1)); }
  memo[key]=r; return r; }
void visit(){ // mirror: keep lab[C] <= n-1-lab[C] or tie-break by lab[U]
  int mc=n-1-lab[C]; if(lab[C]>mc) return; if(lab[C]==mc && lab[U]>n-1-lab[U]) return;
  lines++; vector<char> pres(n,1);
  if(!peelableIn(lab,pres,X)) return; xpeel++; int d=abs(lab[X]-lab[W]); if(d==n-1) xend++;
  if(SHOW && shown<SHOW){ shown++; printf("   c%d u%d w%d x%d A%d B%d | A:",lab[C],lab[U],lab[W],lab[X],lab[VA],lab[VB]); for(int v=6;v<6+p;v++) printf(" %d",lab[v]); printf(" | B:"); for(int v=6+p;v<n;v++) printf(" %d",lab[v]); printf("  (bracket of x %d)\n",d); }
  if(bestDepth<n-2 && lines<=2000000){ auto sl=lab; pres[X]=0; for(int u=0;u<n;u++) if(pres[u]&&sl[u]>lab[X]) sl[u]--; memo.clear(); bestDepth=max(bestDepth,1+more(sl,pres,n-1)); } }
void rec(int i){ if(i==n){ visit(); return; } int v=order[i], par=parent[v];
  int lo=0; if(v>6 && v<6+p) lo=lab[v-1]+1; if(v>6+p) lo=lab[v-1]+1;
  for(int x=lo;x<n;x++) if(!used[x]){ int L=abs(x-lab[par]); if(par>=0 && (L==0||lenUsed[L])) continue; used[x]=1; lenUsed[L]=1; lab[v]=x; rec(i+1); lab[v]=-1; used[x]=0; lenUsed[L]=0; } }
int main(int argc,char**argv){ int PM=atoi(argv[1]), QM= argc>2? atoi(argv[2]) : PM; if(getenv("SHOW")) SHOW=atoi(getenv("SHOW"));
  for(int pp=1;pp<=PM;pp++) for(int qq=1;qq<=min(pp,QM);qq++){ p=pp; q=qq; n=p+q+6; A.assign(n,{}); parent.assign(n,-1);
    auto E=[&](int a,int b){ A[a].push_back(b); A[b].push_back(a); parent[b]=a; };
    E(C,U); E(U,W); E(W,X); E(C,VA); E(C,VB); for(int v=6;v<6+p;v++) E(VA,v); for(int v=6+p;v<n;v++) E(VB,v);
    order.clear(); for(int v=0;v<n;v++) order.push_back(v); // C first, then parents before children
    lab.assign(n,-1); used.assign(n,0); lenUsed.assign(n+1,0); lines=xpeel=xend=0; bestDepth=0; shown=0;
    if(SHOW) printf("Y(%d,%d) n=%d\n",p,q,n);
    for(int x=0;x<n;x++){ lab[C]=x; used[x]=1; rec(1); used[x]=0; }
    printf("Y(%d,%d) n=%d lines %ld | x peels alone %ld | from an end slot %ld | longest single-peel run after x %d of %d\n",p,q,n,lines,xpeel,xend,bestDepth,n-2); fflush(stdout); }
}
