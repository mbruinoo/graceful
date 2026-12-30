// count k-gracious labellings of each tree (input: parent lists). Colour of node 0 = down; label multiset {0..m} mod k,
// lengths (up-down) multiset {1..m} mod k. usage: count n kmin kmax
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int n,m,k,par[64],col[64],lab[64],needV[64],needE[64];
u64 rec(int i){
  if(i==n) return 1;
  u64 s=0; int p=lab[par[i]];
  for(int x=0;x<k;x++){
    if(!needV[x]) continue;
    int d=col[i]? x-p : p-x; d%=k; if(d<0) d+=k;
    if(!needE[d]) continue;
    needV[x]--; needE[d]--; lab[i]=x; s+=rec(i+1); needV[x]++; needE[d]++;
  }
  return s;
}
int main(int c,char**v){
  n=atoi(v[1]); m=n-1; int k0=atoi(v[2]),k1=atoi(v[3]);
  string line;
  while(getline(cin,line)){
    istringstream is(line); par[0]=-1; col[0]=0; for(int i=1;i<n;i++){is>>par[i]; col[i]=!col[par[i]];}
    for(k=k0;k<=k1;k++){
      memset(needV,0,sizeof needV); memset(needE,0,sizeof needE);
      for(int x=0;x<=m;x++) needV[x%k]++; for(int x=1;x<=m;x++) needE[x%k]++;
      u64 s=0; for(int x=0;x<k;x++) if(needV[x]){needV[x]--; lab[0]=x; s+=rec(1); needV[x]++;}
      printf("%llu ",s);
    }
    puts(""); fflush(stdout);
  }
}
