// Coordinator's own check, written from the definition only: count valid deals of a spider.
// Deal numbers m..1; each number goes to some unfinished leg and moves its tip up or down
// (first move up from 0); no label visited twice. Legs of equal length and equal state are not deduplicated
// (counts may include symmetric copies); we only need zero vs nonzero.  usage: ./a.out len1 len2 ...
#include <cstdio>
#include <cstdlib>
#include <vector>
int m,k; int len[16],done_[16],tip[16]; bool used[2048]; long long found=0, nodes=0;
void rec(int c){
  if(found) return; ++nodes;
  if(c==0){found++;return;}
  for(int i=0;i<k;i++){ if(done_[i]==len[i]) continue;
    bool dup=false; for(int j=0;j<i;j++) if(len[j]==len[i]&&done_[j]==done_[i]&&tip[j]==tip[i]) dup=true; if(dup) continue;
    for(int s=1;s>=-1;s-=2){ if(done_[i]==0&&s<0) continue;
      int x=tip[i]+s*c; if(x<1||x>m||used[x]) continue;
      int old=tip[i]; used[x]=true; tip[i]=x; done_[i]++; rec(c-1); done_[i]--; tip[i]=old; used[x]=false; if(found) return; } }
}
int main(int argc,char**argv){ k=argc-1; m=0; for(int i=0;i<k;i++){len[i]=atoi(argv[i+1]); m+=len[i];}
  rec(m); printf("m=%d deal %s nodes=%lld\n",m,found?"EXISTS":"NONE",nodes); }
