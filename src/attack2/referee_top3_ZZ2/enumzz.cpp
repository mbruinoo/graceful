// enumerate top blocks of k legs of length 3 at offset m. usage: enum m k [T] [dump]
// DFS: largest unused length must be x1 of a new leg.
#include <bits/stdc++.h>
using namespace std;
int m,k,T=-1,dump=0,N,M,ZZ=0; // ZZ env: zigzag only (x2<x3<x1) // labels m+1..M
bool ul[200], ulen[200];
long long cnt=0; int cur[64][3]; FILE*out;
// split check: move big=small+L ; if big>T exactly one of small,L > T
inline bool okmove(int big,int sm,int L){ if(T<0||big<=T) return true; return ((sm>T)+(L>T))==1; }
void rec(int d,int top){
  if(d==k){ cnt++; if(dump){ for(int i=0;i<k;i++) fprintf(out,"%d %d %d ",cur[i][0],cur[i][1],cur[i][2]); fprintf(out,"\n");} return;}
  while(top>m && ulen[top]) top--;
  if(top<=m) return;
  int v=top; if(ul[v]) return; // label v must be unused too
  ulen[v]=1; ul[v]=1;
  for(int x2=m+1;x2<=M;x2++){ if(ul[x2]) continue; if(ZZ && x2>v) continue; int L2=abs(v-x2); if(L2<=m||L2>=v||ulen[L2]) continue;
    if(!okmove(max(v,x2),min(v,x2),L2)) continue;
    ul[x2]=1; ulen[L2]=1;
    for(int x3=m+1;x3<=M;x3++){ if(ul[x3]) continue; if(ZZ && (x3<x2 || x3>v)) continue; int L3=abs(x2-x3); if(L3<=m||L3>=L2||ulen[L3]) continue;
      if(!okmove(max(x3,x2),min(x3,x2),L3)) continue;
      ul[x3]=1; ulen[L3]=1; cur[d][0]=v;cur[d][1]=x2;cur[d][2]=x3;
      rec(d+1,v-1);
      ul[x3]=0; ulen[L3]=0; }
    ul[x2]=0; ulen[L2]=0; }
  ulen[v]=0; ul[v]=0;
}
int main(int c,char**a){ m=atoi(a[1]);k=atoi(a[2]); if(c>3)T=atoi(a[3]); if(c>4){dump=1;out=fopen(a[4],"w");} ZZ=getenv("ZZ")!=0; M=m+3*k; rec(0,M); printf("m=%d k=%d T=%d count=%lld\n",m,k,T,cnt); }
