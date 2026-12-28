#include "lemw.h"
long closed=0,openr=0,maxlen=0;
static int nodes(const Word&a){int n=0;for(int c:a)n+=c+1;return n;}
void rec(Word&L,int vh,Word&Rr,int vpos){
  BW B[4]; int k0; if(fourKappa(L,vh,Rr,vpos,0,B,k0)&&fourKappa(L,vh,Rr,vpos,1,B,k0)){ closed++; return; }
  if(nodes(L)+nodes(Rr)>=18+3){ openr++; if(openr<8){printf("open vh=%d vpos=%d L=",vh,vpos); for(int c:L)printf("%d",c); printf(" R="); for(int c:Rr)printf("%d",c); puts(""); } return; }
  Word&S= nodes(L)<=nodes(Rr)?L:Rr;
  for(int c=0;c<4;c++){ S.push_back(c); Word w(L.rbegin(),L.rend()); w.push_back(vh); w.insert(w.end(),Rr.begin(),Rr.end()); if(classD(w)) rec(L,vh,Rr,vpos); S.pop_back(); } }
int main(){ int cases[5][2]={{1,1},{2,1},{2,2},{3,1},{3,2}}; for(auto&cs:cases){ Word L,Rr; rec(L,cs[0],Rr,cs[1]); printf("letter %d node %d: closed %ld open %ld (so far)\n",cs[0],cs[1],closed,openr); fflush(stdout);} }
