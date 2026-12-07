// Referee's exhaustive enumeration of top blocks (offset m, k legs of length 2).
// Scan labels ascending; each label is outer (a v) or inner (a u). An inner label u makes a leg:
//   sum:  v+x=u, v,x<u outer, v-role and x-role unused (v==x allowed: loop)
//   diff: v=u+x, x<u outer with x-role unused, v>u becomes forced outer, v-role unused.
// usage: ./enum m k [dump] ; prints stats ("hole" = sub-interval top block at higher offset)
#include <bits/stdc++.h>
using namespace std;
int m,k,top; bool dump;
int st[200]; char vu[200], xu[200];
vector<pair<int,int>> legs;
long long total=0, zig=0, holeCnt=0, k2ok=0,k2bad=0;
set<pair<int,int>> holes;
int nout=0, nin=0;
void finish(){
  total++;
  bool allsum=true; for(auto&l:legs) if(l.first<l.second) allsum=false;
  if(allsum) zig++;
  if(k==2*m+1){
    bool ok=true; for(auto&l:legs){ if(!(l.second<l.first)) ok=false; if(l.second<m+1||l.second>3*m+1) ok=false;}
    if(ok) k2ok++; else k2bad++;
  }
  bool has=false;
  for(int h=m+1;h<=top-2;h++) for(int j=1;h+2*j<=top;j++){
    int c=0; bool ok=true;
    for(auto&l:legs){
      int u=l.first,v=l.second;
      if(u>h&&u<=h+2*j&&v>h&&v<=h+2*j){ c++; if(abs(u-v)<=h){ok=false;break;} }
    }
    if(ok&&c==j){ has=true; holes.insert({h,j}); }
  }
  if(has) holeCnt++;
  if(dump){ for(auto&l:legs) printf("%d:%d ",l.first,l.second); printf("\n"); }
}
void rec(int l){
  if(nout>k||nin>k) return;
  if(l>top){
    for(int v=m+1;v<=top;v++) if(st[v]==1&&!(vu[v]&&xu[v])) return;
    finish(); return;
  }
  if(st[l]==3){ st[l]=1; rec(l+1); st[l]=3; return; }
  // outer
  st[l]=1; nout++; rec(l+1); nout--; st[l]=0;
  // inner
  st[l]=2; nin++;
  for(int v=m+1; v<l; v++){ int x=l-v; if(x<m+1||x>=l) continue;
    if(st[v]==1&&!vu[v]&&st[x]==1&&!xu[x]){
      vu[v]=1;xu[x]=1; legs.push_back({l,v}); rec(l+1); legs.pop_back(); vu[v]=0;xu[x]=0; } }
  for(int x=m+1;x<l;x++){ int v=l+x; if(v>top) break;
    if(st[x]==1&&!xu[x]&&!vu[v]&&(st[v]==0||st[v]==3)){
      int old=st[v]; if(old==0){st[v]=3;nout++;}
      vu[v]=1;xu[x]=1; legs.push_back({l,v}); rec(l+1); legs.pop_back(); vu[v]=0;xu[x]=0;
      if(old==0){st[v]=0;nout--;} } }
  nin--; st[l]=0;
}
int main(int argc,char**argv){
  m=atoi(argv[1]);k=atoi(argv[2]);dump=argc>3;top=m+2*k;
  rec(m+1);
  fprintf(stderr,"m=%d k=%d blocks=%lld zigzagonly=%lld withHole=%lld",m,k,total,zig,holeCnt);
  if(k==2*m+1) fprintf(stderr," k=2m+1:(all v<u & O=[m+1,3m+1])=%lld bad=%lld",k2ok,k2bad);
  fprintf(stderr,"\n");
  if(holeCnt){ fprintf(stderr,"  hole(h,j) seen:"); for(auto&p:holes) fprintf(stderr," (%d,%d)",p.first,p.second); fprintf(stderr,"\n"); }
}
