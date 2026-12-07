// Referee FF: exhaustive deal search for spider (L,a,b,...) legs. usage: dfs mode L0 L1 a b ...
// mode 0: existence (stop at first deal); mode 1: count all deals + non-alternating deals of long leg
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstring>
using namespace std;
int m, K; int rem_[8], tip[8]; bool used[4000]; long long nodes, ndeal, nonalt; int mode; bool found;
int lastdir[8]; bool alt_ok; // leg 0 is long
int nonaltflag;
bool feasible(int d){ // every unused label must chain (gaps<=d) to a tip that still has edges
  int comp_has_tip=1; int last=-1000000; bool pend=false; bool hastip=false; int cnt=0;
  // positions: unused labels and tips of unfinished legs; scan 1..m plus tip 0
  static char mark[4000];
  // mark tips
  for(int i=0;i<K;i++) if(rem_[i]) mark[tip[i]]=1;
  bool ok=true; bool inc=false; int lastpos=-1000000; bool compUnused=false, compTip=false;
  for(int x=0;x<=m;x++){
    bool t=mark[x]; bool u=(x>=1&&!used[x]);
    if(!t&&!u) continue;
    if(x-lastpos>d){ if(compUnused&&!compTip){ok=false;break;} compUnused=false;compTip=false; }
    if(t) compTip=true; if(u) compUnused=true; lastpos=x;
  }
  if(ok&&compUnused&&!compTip) ok=false;
  for(int i=0;i<K;i++) mark[tip[i]]=0;
  return ok;
}
void rec(int d){
  if(mode==0&&found) return;
  nodes++;
  if(d>0&&!feasible(d)) return;
  if(d==0){ ndeal++; if(nonaltflag) nonalt++; found=true; return; }
  for(int i=0;i<K;i++){
    if(!rem_[i]) continue;
    int p=tip[i];
    for(int s=1;s>=-1;s-=2){
      int q=p+s*d; if(q<1||q>m||used[q]) continue;
      int sd=lastdir[i], sna=nonaltflag;
      if(i==0){ if(lastdir[0]==s) nonaltflag=1; }
      used[q]=1; tip[i]=q; rem_[i]--; lastdir[i]=s;
      rec(d-1);
      used[q]=0; tip[i]=p; rem_[i]++; lastdir[i]=sd; nonaltflag=sna;
      if(mode==0&&found) return;
    }
  }
}
int main(int argc,char**argv){
  mode=atoi(argv[1]); int L0=atoi(argv[2]),L1=atoi(argv[3]); K=argc-3;
  for(int L=L0;L<=L1;L++){
    int legs[8]; legs[0]=L; m=L; for(int i=1;i<K;i++){legs[i]=atoi(argv[3+i]); m+=legs[i];}
    memset(used,0,sizeof used); for(int i=0;i<K;i++){rem_[i]=legs[i];tip[i]=0;lastdir[i]=-1;} // lastdir=-1 so first up step is "alternating"
    nodes=ndeal=nonalt=0;found=false;nonaltflag=0;
    rec(m);
    printf("L=%d m=%d deals=%lld nonalt=%lld nodes=%lld %s\n",L,m,ndeal,nonalt,nodes,ndeal?"HAS":"NONE");
    fflush(stdout);
  }
}
