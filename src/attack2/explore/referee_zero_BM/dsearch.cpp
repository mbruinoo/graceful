// Generic exhaustive search: does D(a,b) (w joined to centres of K_{1,a}, K_{1,b}) have a graceful labelling with w = 0?
// Vertices: w, c1 (a leaves), c2 (b leaves). m=a+b+2. No use of the divisor rule. Leaves of one star are chosen in increasing label order (symmetry only).
// Also compares with the rule 2.3 as written in REPORT (implemented independently here).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int m;
u64 usedLab, usedLen;
bool placeLeaves(int c,int cnt,int start,int phase,int a,int b,int c1,int c2);
bool search(int a,int b){
  m=a+b+2;
  for(int c1=1;c1<=m;c1++) for(int c2=1;c2<=m;c2++){
    if(c1==c2) continue;
    if(c1==m && c2==m) continue;
    // lengths m? edge w-c1 length c1, w-c2 length c2: distinct automatically
    usedLab=1ULL|(1ULL<<c1)|(1ULL<<c2); usedLen=(1ULL<<c1)|(1ULL<<c2);
    if(placeLeaves(c1,a,1,0,a,b,c1,c2)) return true;
  }
  return false;
}
bool placeLeaves(int c,int cnt,int start,int phase,int a,int b,int c1,int c2){
  if(cnt==0){
    if(phase==0) return placeLeaves(c2,b,1,1,a,b,c1,c2);
    return true;
  }
  for(int x=start;x<=m;x++){
    if(usedLab>>x&1) continue;
    int L=abs(x-c); if(usedLen>>L&1) continue;
    usedLab|=1ULL<<x; usedLen|=1ULL<<L;
    bool r=placeLeaves(c,cnt-1,x+1,phase,a,b,c1,c2);
    usedLab&=~(1ULL<<x); usedLen&=~(1ULL<<L);
    if(r) return true;
  }
  return false;
}
// rule 2.3 as stated
bool rule(int a,int b){
  int mm=a+b+2;
  for(int d=1;2*d<=mm;d++) if(mm%d==0)
    for(int j=0;j<=d-1;j++){
      if(d%2==1 && j%2==1) continue;
      int t=mm/d-2+j; if(a==t||b==t) return true;
    }
  return false;
}
int main(int argc,char**argv){
  int S=atoi(argv[1]); int dis=0,tot=0,yes=0;
  for(int s=2;s<=S;s++){
    string line; 
    for(int b=1;2*b<=s;b++){int a=s-b; bool e=search(a,b); bool r=rule(a,b); tot++; yes+=e; if(e!=r){dis++; printf("DISAGREE a=%d b=%d exh=%d rule=%d\n",a,b,e,r);} if(!e) line+=" ("+to_string(a)+","+to_string(b)+")";}
    printf("a+b=%d m=%d failing:%s\n",s,s+2,line.c_str()); fflush(stdout);
  }
  printf("pairs %d, labellable %d, disagreements %d\n",tot,yes,dis);
}
