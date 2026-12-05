// own enumerator of oriented Skolem sequences (definition from REPORT.md text)
#include <bits/stdc++.h>
using namespace std;
int J; vector<int> cellUsed, tgtUsed, usedI; long long cnt=0; bool pr;
vector<array<int,3>> cur; // i,a,mark(0=L,1=U)
void rec(int p){
  while(p<=2*J && cellUsed[p]) p++;
  if(p>2*J){ cnt++; if(pr){ vector<array<int,3>> s=cur; sort(s.begin(),s.end()); for(auto&x:s) printf("%d:%d:%d ",x[0],x[1],x[2]); puts(""); } return; }
  for(int i=1;i<=J;i++){ if(usedI[i]) continue; int b=p+i; if(b>2*J||cellUsed[b]) continue;
    for(int mk=0;mk<2;mk++){ int v= mk==0? b : b+i; if(v<J+1||v>2*J||tgtUsed[v]) continue;
      usedI[i]=1;cellUsed[p]=cellUsed[b]=1;tgtUsed[v]=1;cur.push_back({i,p,mk});
      rec(p+1);
      cur.pop_back();usedI[i]=0;cellUsed[p]=cellUsed[b]=0;tgtUsed[v]=0; } }
}
int main(int c,char**v){ J=atoi(v[1]); pr=c>2; cellUsed.assign(2*J+2,0);tgtUsed.assign(2*J+2,0);usedI.assign(J+2,0); rec(1); fprintf(stderr,"J=%d count=%lld\n",J,cnt);}
