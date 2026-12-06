// TOP BLOCKS.  A top block at offset m for legs L_1..L_k (N = sum L_i) is a deal of these legs from a centre at 0
// in which every label and every number lies in [m+1, m+N]: numbers m+N, m+N-1, ..., m+1 are handed to the legs
// one at a time (leg i gets L_i of them), each moves that leg's tip up or down (first move up from 0), no label twice.
// If S has a valid deal on m edges, S + (legs) has a valid deal (S lives on labels 0..m, numbers 1..m).
// Offset 0 = an ordinary valid deal.
// Usage:  tb m L1 L2 ...          find one (prints it)
//         tb scan m Nmax [minlegs] every leg multiset with total N <= Nmax and >= minlegs legs; prints NONE lines
// env: ZLIMIT (node limit, default 2e8), ZIG=1 (zigzag legs only)
#include <bits/stdc++.h>
using namespace std;
int k,m,N; int L[128], cnt_[128], cur[128]; bool used[1024]; vector<int> w[128]; long long nodes, LIMIT; bool ZIG=false;
int rec(int t){
  if(t==m) return 1; if(++nodes>LIMIT) return -1;
  for(int i=0;i<k;i++){ if(cnt_[i]==L[i]) continue;
    if(cnt_[i]==0){ bool dup=false; for(int j=0;j<i;j++) if(L[j]==L[i]&&cnt_[j]==0){dup=true;break;} if(dup) continue; }
    for(int sg=0; sg<(cnt_[i]>0&&!ZIG?2:1); sg++){
      int x;
      if(cnt_[i]==0) x=t; else if(ZIG) x=(cnt_[i]%2==0)?cur[i]+t:cur[i]-t; else x= sg==0? cur[i]-t : cur[i]+t;
      if(x<=m||x>m+N||used[x]) continue;
      int old=cur[i]; cur[i]=x; used[x]=1; cnt_[i]++; w[i].push_back(x>old?t:-t);
      int r=rec(t-1); if(r==1) return 1;
      w[i].pop_back(); cnt_[i]--; used[x]=0; cur[i]=old; if(r<0) return -1; } }
  return 0; }
int solve(){ N=0; for(int i=0;i<k;i++){ N+=L[i]; cnt_[i]=0; cur[i]=0; w[i].clear(); } memset(used,0,sizeof used); nodes=0; return rec(m+N); }
void show(){ for(int i=0;i<k;i++){ printf("  [%d]",L[i]); for(int x:w[i]) printf(" %+d",x); printf("\n"); } }
vector<int> part; long long total=0,none=0,unres=0; int MINLEGS=1;
void gen(int rem,int mx){ if(rem==0){ if((int)part.size()<MINLEGS) return; if(getenv("NOLEAF")) for(int x:part) if(x==1) return; k=part.size(); for(int i=0;i<k;i++) L[i]=part[i]; total++; int r=solve();
    if(r==0){none++; printf("NONE:"); for(int x:part) printf(" %d",x); printf("\n");} else if(r<0){unres++; printf("UNRES:"); for(int x:part) printf(" %d",x); printf("\n");} fflush(stdout); return; }
  for(int x=min(rem,mx);x>=1;x--){ part.push_back(x); gen(rem-x,x); part.pop_back(); } }
int main(int argc,char**argv){ LIMIT=getenv("ZLIMIT")?atoll(getenv("ZLIMIT")):200000000LL; if(getenv("ZIG")) ZIG=true;
  if(string(argv[1])=="scan"){ m=atoi(argv[2]); int Nmax=atoi(argv[3]); if(argc>4) MINLEGS=atoi(argv[4]);
    for(int n=1;n<=Nmax;n++){ total=none=unres=0; gen(n,n); printf("m=%d N=%d multisets=%lld none=%lld unresolved=%lld\n",m,n,total,none,unres); fflush(stdout);} return 0; }
  m=atoi(argv[1]); k=argc-2; for(int i=0;i<k;i++) L[i]=atoi(argv[i+2]); sort(L,L+k,greater<int>()); int r=solve();
  printf(r==1?"found\n":r==0?"none\n":"unresolved\n"); if(r==1) show(); }
