// Coordinator: every spider with m edges and at least 3 legs: does it have a valid deal?
// From the definition (see coordinator_check.cpp). A spider with legs of length 1 is first tried without them
// (Lemma 6: a deal of the rest extends), then in full. Prints spiders with NONE (exhaustive) or UNRESOLVED (node cap).
// usage: ./a.out m [nodecap]
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m,k; int len[64],done_[64],tip[64]; bool used[4096]; long long nodes,cap; int found;
void rec(int c){
  if(found||nodes>cap) return; ++nodes;
  if(c==0){found=1;return;}
  for(int i=0;i<k;i++){ if(done_[i]==len[i]) continue;
    bool dup=false; for(int j=0;j<i;j++) if(len[j]==len[i]&&done_[j]==done_[i]&&tip[j]==tip[i]){dup=true;break;} if(dup) continue;
    for(int s=1;s>=-1;s-=2){ if(done_[i]==0&&s<0) continue;
      int x=tip[i]+s*c; if(x<1||x>m||used[x]) continue;
      int old=tip[i]; used[x]=true; tip[i]=x; done_[i]++; rec(c-1); done_[i]--; tip[i]=old; used[x]=false; if(found||nodes>cap) return; } }
}
int solve(const vector<int>&L){ // 1 exists, 0 none, -1 unresolved
  k=L.size(); m=0; for(int i=0;i<k;i++){len[i]=L[i];done_[i]=0;tip[i]=0;m+=L[i];}
  for(int i=0;i<=m;i++) used[i]=false; nodes=0; found=0; rec(m);
  return found?1:(nodes>cap?-1:0); }
long long tot=0,none=0,unres=0;
void gen(int rem,int mx,vector<int>&L){
  if(rem==0){ if(L.size()<3) return; tot++;
    vector<int> core; for(int x:L) if(x>1) core.push_back(x);
    int r=-2; if(core.size()>=1 && core.size()<L.size()) { r=solve(core); if(r==1) return; }
    r=solve(L); if(r==1) return;
    if(r==0) none++; else unres++;
    printf("%s:",r==0?"NONE":"UNRESOLVED"); for(int x:L) printf(" %d",x); printf("\n"); fflush(stdout); return; }
  for(int x=mx<rem?mx:rem;x>=1;x--){ L.push_back(x); gen(rem-x,x,L); L.pop_back(); } }
int main(int argc,char**argv){ int M=atoi(argv[1]); cap=argc>2?atoll(argv[2]):20000000LL; vector<int>L; gen(M,M,L);
  printf("m=%d (n=%d) spiders=%lld none=%lld unresolved=%lld\n",M,M+1,tot,none,unres); }
