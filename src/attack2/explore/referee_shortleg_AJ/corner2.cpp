// Referee AJ: independent re-implementation of the bottom-corner relaxation of Lemma B.
// Positions are ranks relative to H (pos 0 = rank H).  Roles from Lemma NL; below the core: valley, above: high.
// Lengths 2,3,... are dealt in increasing order to the tails of the two legs A,B (not S): a tail starts at a free tip
// of A/B (even tip -> neighbour high = tip+L; odd tip -> neighbour valley = tip-L), or extends its inner end
// (valley -> high above, high -> valley below).  Every label used once; S's tip reserved; nothing else reserved.
#include <cstdio>
#include <string>
#include <set>
using namespace std;
string core; int lo; int best;
char role(int r){ int i=r-lo; if(i<0) return 'V'; if(i>=(int)core.size()) return 'H'; return core[i]; }
set<int> used; int tl[2], tdir[2], nt;
void rec(int L){
  if(L-1>best) best=L-1; if(L>60) return;
  for(int i=0;i<(int)core.size();i++){ int t=lo+i; char c=role(t); if(nt==2||used.count(t)) continue;
    if(c=='E'){ int u=t+L; if(!used.count(u)&&role(u)=='H'){ used.insert(t);used.insert(u); tl[nt]=u; tdir[nt]=-1; nt++; rec(L+1); nt--; used.erase(t);used.erase(u);} }
    if(c=='O'){ int u=t-L; if(!used.count(u)&&role(u)=='V'){ used.insert(t);used.insert(u); tl[nt]=u; tdir[nt]=+1; nt++; rec(L+1); nt--; used.erase(t);used.erase(u);} } }
  for(int j=0;j<nt;j++){ int e=tl[j], d=tdir[j], u=e+d*L; if(used.count(u)) continue; if(role(u)!=(d>0?'H':'V')) continue;
    used.insert(u); tl[j]=u; tdir[j]=-d; rec(L+1); tdir[j]=d; tl[j]=e; used.erase(u); }
}
int main(){
  const char* cs[][2]={{"VVSEEH","(3,0) S@H+1"},{"VVESEH","(3,0) S@H+2"},{"VVEESH","(3,0) S@H+3"},{"VSVEOH","(2,1)a S@H"},{"VEVSOH","(2,1)a S@H+2"},
   {"VVSEHO","(2,1)b S@H+1"},{"VVESHO","(2,1)b S@H+2"},{"VSVOOH","(1,2)a S@H"},{"VVSOHO","(1,2)b S@H+1"}};
  for(auto&c:cs){ core=c[0]; lo=-1; best=1; used.clear(); nt=0; for(int i=0;i<(int)core.size();i++) if(core[i]=='S') used.insert(lo+i); rec(2); printf("%-14s %s longest run 2..%d\n",c[1],c[0],best); }
}
