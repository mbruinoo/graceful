// brute force: does a top block at offset m with a leaves and b 2-edge legs exist? from the definition.
#include <bits/stdc++.h>
using namespace std;
int m,N,A,B; typedef unsigned long long u64;
long long lo,hi; // labels/lengths in [lo,hi]
bool dfs(u64 lab,u64 len,int a,int b){
  // find smallest unused label
  int x=-1; for(int t=lo;t<=hi;t++) if(!(lab>>t&1)){x=t;break;}
  if(x<0) return a==0&&b==0;
  // leaf
  if(a>0 && !(len>>x&1)) if(dfs(lab|1ULL<<x,len|1ULL<<x,a-1,b)) return true;
  if(b>0){
    for(int y=x+1;y<=hi;y++){ if(lab>>y&1) continue;
      // x first, y second: need y-x<x ; length x, y-x
      {int d=y-x; if(d<x && d>=lo && !(len>>x&1) && !(len>>d&1) && x!=d)
        if(dfs(lab|1ULL<<x|1ULL<<y,len|1ULL<<x|1ULL<<d,a,b-1)) return true;}
      // y first, x second: d=y-x<y always
      {int d=y-x; if(d>=lo && !(len>>y&1) && !(len>>d&1) && y!=d)
        if(dfs(lab|1ULL<<x|1ULL<<y,len|1ULL<<y|1ULL<<d,a,b-1)) return true;}
    }
  }
  return false;
}
int main(int argc,char**argv){
  int M=atoi(argv[1]); int bad=0,tot=0,ex=0;
  for(m=1;m<=M;m++) for(B=1;B<=2*m+3;B++) for(A=0;A<=m+2;A++){
    N=A+2*B; lo=m+1; hi=m+N; if(hi>=63){printf("skip\n");continue;}
    bool e=dfs(0,0,A,B);
    int need=2*m+1+((B%2==0)?1:0); bool pred=(2*A+B>=need);
    tot++; if(e) ex++;
    if(e!=pred){bad++;printf("DISAGREE m=%d a=%d b=%d exists=%d pred=%d\n",m,A,B,e,pred);}
  }
  printf("cases %d, exist %d, disagreements %d\n",tot,ex,bad);
}
