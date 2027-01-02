// Referee A, own lead: can every non-leaf node of a few-leaf tree carry 0?
// Random subdivisions of small trees; backtracking over lengths n, n-1, ..., 1.
#include <bits/stdc++.h>
using namespace std;
int N; vector<pair<int,int>> E; vector<int> lab, usedE, usedL; long long steps, lim; mt19937 rng(7);
bool rec(int L){
  if(L==0) return true;
  if(++steps>lim) return false;
  for(size_t i=0;i<E.size();i++){ if(usedE[i]) continue; int u=E[i].first,v=E[i].second;
    if(lab[u]<0 && lab[v]<0){
      for(int x=0;x+L<=N;x++){ if(usedL[x]||usedL[x+L]) continue;
        for(int o=0;o<2;o++){ lab[u]=o?x+L:x; lab[v]=o?x:x+L; usedL[x]=usedL[x+L]=1; usedE[i]=1;
          if(rec(L-1)) return true; usedE[i]=0; usedL[x]=usedL[x+L]=0; lab[u]=lab[v]=-1; if(steps>lim) return false; } }
    } else {
      if(lab[u]<0) swap(u,v);
      if(lab[v]>=0){ if(abs(lab[u]-lab[v])==L){ usedE[i]=1; if(rec(L-1)) return true; usedE[i]=0; if(steps>lim) return false; return false; } continue; }
      for(int s=-1;s<=1;s+=2){ int y=lab[u]+s*L; if(y<0||y>N||usedL[y]) continue;
        lab[v]=y; usedL[y]=1; usedE[i]=1; if(rec(L-1)) return true; usedE[i]=0; usedL[y]=0; lab[v]=-1; if(steps>lim) return false; }
    }
  }
  return false;
}
// 1 found, 0 none (search finished), -1 gave up
int solve(int n,const vector<pair<int,int>>& edges,int root){
  N=n-1; E=edges;
  for(int t=0;t<60;t++){
    shuffle(E.begin(),E.end(),rng); lab.assign(n,-1); usedE.assign(E.size(),0); usedL.assign(n,0);
    lab[root]=0; usedL[0]=1; steps=0; lim=(t<59?20000LL<<(t/12):50000000LL);
    if(rec(N)) { vector<int> seen(n,0); for(auto&e:E){int d=abs(lab[e.first]-lab[e.second]); assert(d>0&&!seen[d]); seen[d]=1;} assert(lab[root]==0); return 1; }
    if(steps<=lim) return 0;
  }
  return -1;
}
static void addpath(vector<pair<int,int>>&e,int a,int b,int len,int&n){ int p=a; for(int i=1;i<len;i++){e.push_back({p,n}); p=n++;} e.push_back({p,b}); }
int main(){
  // 1. the example of section 1: stars with a, b leaves, middle node w, bare path of s edges at w
  int ab[][2]={{1,2},{2,3},{1,4},{0,3},{0,5}};
  for(auto&q:ab) for(int s=1;s<=5;s++){
    int a=q[0],b=q[1],n=3; vector<pair<int,int>> e={{0,1},{0,2}};
    for(int i=0;i<a;i++) e.push_back({1,n++});
    for(int i=0;i<b;i++) e.push_back({2,n++});
    int p=0; for(int i=0;i<s;i++){e.push_back({p,n}); p=n++;}
    printf("two stars %d,%d, path %d: far end carries 0: %d, middle node carries 0: %d\n",a,b,s,solve(n,e,p),solve(n,e,0));
  }
  // 2. random subdivided trees with at most 5 leaves, every non-leaf node as root
  time_t t0=time(0); long trees=0,nodes=0,none=0,gave=0;
  while(time(0)-t0<300){
    int k=3+rng()%5; int n=k+1; vector<pair<int,int>> sk,e;
    for(int i=1;i<=k;i++) sk.push_back({(int)(rng()%i),i});
    vector<int> d(k+1,0); for(auto&x:sk){d[x.first]++;d[x.second]++;}
    if(count(d.begin(),d.end(),1)>5) continue;
    int maxs=2+rng()%6;
    for(auto&x:sk) addpath(e,x.first,x.second,1+rng()%maxs,n);
    if(n>30) continue;
    vector<int> dg(n,0); for(auto&x:e){dg[x.first]++;dg[x.second]++;}
    bool longer=false; for(int i=k+1;i<n;i++) longer=true;
    if(!longer) continue;
    trees++;
    for(int r=0;r<n;r++) if(dg[r]>1){ nodes++; int s=solve(n,e,r); if(s==0){none++; printf("NO: n=%d root=%d edges",n,r); for(auto&x:e)printf(" %d-%d",x.first,x.second); puts("");} if(s<0){gave++;} }
  }
  printf("random subdivided trees (at most 5 leaves, at most 30 nodes): %ld trees, %ld non-leaf nodes, %ld with no labelling, %ld given up\n",trees,nodes,none,gave);
}
