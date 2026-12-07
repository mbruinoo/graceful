// Fails example: m=4, brackets 0-1,0-3,0-4,2-4; for every vertex label u and k=1..12, which p work (brute force from definition).
// Also: u at label 0, least k0 such that every graceful g on m edges has a working p for every k0<=k<=K.
#include <bits/stdc++.h>
using namespace std;
int m,W,P,up,maxL; vector<pair<int,int>> E; vector<char> uL,uC;
unordered_set<unsigned long long> memo;
unsigned long long key(){unsigned long long k=0; for(int i=0;i<W;i++) k=k*2+uC[i]; for(int L=1;L<=maxL;L++) k=k*2+uL[L]; return k;}
bool bt(){ int c=-1; for(int i=0;i<W;i++) if(!uC[i]){c=i+P;break;} if(c<0) return true; unsigned long long ky=key(); if(memo.count(ky)) return false; uC[c-P]=1;
  for(int o=c+1;o<P+W;o++) if(!uC[o-P]){ uC[o-P]=1; for(int s=0;s<2;s++){int a=s?o:c,b=s?c:o;int L1=abs(up-a),L2=abs(a-b);
    if(L1==L2||L1>maxL||L2>maxL||uL[L1]||uL[L2]) continue; uL[L1]=uL[L2]=1; bool r=bt(); uL[L1]=uL[L2]=0; if(r){uC[o-P]=0;uC[c-P]=0;return true;}} uC[o-P]=0;}
  uC[c-P]=0; memo.insert(ky); return false;}
bool works(int p,int k,int ul){ W=2*k;P=p;maxL=m+W;uL.assign(maxL+1,0);uC.assign(W,0);
  for(int L=1;L<=m;L++){int x=E[L].first,y=E[L].second;int nl=(y>=p?y+W:y)-(x>=p?x+W:x); if(uL[nl]) return false; uL[nl]=1;}
  up= ul>=p?ul+W:ul; memo.clear(); return bt();}
int main(){ setvbuf(stdout,0,_IONBF,0);
  m=4; E={{0,0},{0,1},{2,4},{0,3},{0,4}};
  for(int ul=0;ul<=4;ul++){ printf("u=label %d:",ul); for(int k=1;k<=10;k++){ string s; for(int p=1;p<=4;p++) if(works(p,k,ul)) s+=char('0'+p); printf(" k%d[%s]",k,s.c_str()); } printf("\n"); }
  // k0 table, u at label 0
  for(m=1;m<=5;m++){ int K=9; vector<int> par(m+1); E.assign(m+1,{0,0}); int worst=0;
    function<int(int)> f=[&](int x){return par[x]==x?x:f(par[x]);};
    function<void(int)> rec=[&](int L){ if(!L){ int last=0; for(int k=1;k<=K;k++){bool ok=false; for(int p=1;p<=m&&!ok;p++) ok=works(p,k,0); if(!ok) last=k;} worst=max(worst,last); return;}
      for(int x=0;x+L<=m;x++){int a=f(x),b=f(x+L); if(a==b) continue; par[a]=b; E[L]={x,x+L}; rec(L-1); par[a]=a;} };
    for(int i=0;i<=m;i++) par[i]=i; rec(m); printf("m=%d u=0: largest failing k (k<=%d) = %d -> k0=%d\n",m,K,worst,worst+1); }
}
