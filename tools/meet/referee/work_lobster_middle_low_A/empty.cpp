// Referee A: for which start cases does a word exist, as far as the first k letters of W, its last letter and ALL of R can tell?  (own test of "no such word", from hypotheses only)
// usage: empty k  -> lines  H|L aR bR da db sF sL 0|1 ; compare with the start cases in which the writer's tree has a layout
#define main main_endown
#include "endown.cpp"
#undef main
static long nodes_;
static bool dfs(Engine&e,int k){nodes_++;if(!e.possible())return false;int s=(int)e.st.s[2].size()<k?2:e.st.s[3].empty()?3:4;
  if(s==4){int ra=e.c.aR,rb=e.c.bR,sd=1^e.c.sL;for(char ch:e.st.s[4]){ra-=cnt(ch-'0',sd,0);rb-=cnt(ch-'0',sd,1);sd^=1;}if(ra==0&&rb==0)return true;}
  for(int l=0;l<3;l++){e.st.s[s].push_back('0'+l);bool r=dfs(e,k);e.st.s[s].pop_back();if(r)return true;}return false;}
int main(int c,char**v){int k=atoi(v[1]);for(int H=1;H>=0;H--)for(int nR=0;nR<=(H?25:18);nR++)for(int a=0;a<=nR;a++){int b=nR-a;for(int da=1;da<=2;da++)for(int db=H?1:1-b;db<=(H?2:0);db++)for(int sF=0;sF<2;sF++)for(int sL=0;sL<2;sL++){
    if(nR==0&&sL==0)continue;Engine e;e.init(Case{a,b,da,db,sF,sL,(bool)H,nR});printf("%c %d %d %d %d %d %d %d\n",H?'H':'L',a,b,da,db,sF,sL,(int)dfs(e,k));}}}
