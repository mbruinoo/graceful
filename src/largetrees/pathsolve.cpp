// alpha-labelling of the path on n nodes (sum form) with node 0 on place x, by backtracking with pruning and restarts.
// Reads lines "n x"; writes the places, or "none". Used only by verify6.py to build witnesses (which it re-checks).
#include <bits/stdc++.h>
using namespace std;
int n,x,c[2]; vector<int> path; vector<char> used[2],sm; long steps,lim; mt19937 rng(1); int mode;
bool alive(){ // every unused sum must still be obtainable
  int last=path.back(), lc=(path.size()-1)%2;
  for(int s=0;s<=n-2;s++){ if(sm[s]) continue; bool ok=0;
    int q=s-last; if(q>=0&&q<c[1-lc]&&!used[1-lc][q]) continue;
    for(int p=max(0,s-c[1]+1);p<c[0]&&p<=s;p++) if(!used[0][p]&&!used[1][s-p]){ok=1;break;}
    if(!ok) return 0; }
  return 1; }
int deg(int p,int col){ int d=0; for(int q=0;q<c[1-col];q++) if(!used[1-col][q]&&p+q<=n-2&&!sm[p+q]) d++; return d; }
bool go(){
  if((int)path.size()==n) return 1;
  if(++steps>lim) return 0;
  int i=path.size(), col=i%2, last=path.back();
  vector<pair<double,int>> L;
  for(int p=0;p<c[col];p++){ if(used[col][p]||p+last>n-2||sm[p+last]) continue;
    double ext=-fabs(p+last-(n-2)/2.0), w=deg(p,col);
    double key = mode==0? ext : mode==1? w*4+ext/ n*8 : w + (rng()%100)/60.0 + ext/n;
    if(mode==0) key+=(rng()%100)/300.0;
    L.push_back({key,p}); }
  sort(L.begin(),L.end());
  for(auto&pr:L){ int p=pr.second; used[col][p]=1; sm[p+last]=1; path.push_back(p);
    if(alive() && go()) return 1;
    path.pop_back(); used[col][p]=0; sm[p+last]=0; if(steps>lim) return 0; }
  return 0; }
int main(){ while(cin>>n>>x){ c[0]=(n+1)/2; c[1]=n/2; bool found=0;
    for(int r=0;r<300&&!found;r++){ mode=r%3; lim=2000+200*r; steps=0; path={x}; used[0].assign(c[0]+1,0); used[1].assign(c[1]+1,0); sm.assign(n,0); used[0][x]=1; found=go(); }
    if(found) for(int v:path) printf("%d ",v); else printf("none"); printf("\n"); fflush(stdout); } }
