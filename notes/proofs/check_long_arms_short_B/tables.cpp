// Reader B (long_arms_short_B_29dec.md): the two tables of starts, found from nothing.
// A: u on place 4, x at depth <= 3, starts of <= 8 letters.   B: u on place c in {1,4}, c >= 1 + (first letter non-zero),
// x at depth <= 5, starts of <= 6 letters.   Row: start c depth places (places in the order of T("0"+start)).
#include "../check_lobster_every_B/lib.h"
static int L, maxd; static vector<int> cs; static int rows_, bad;
static void go(const W&s){
  if(!s.empty()){ T t("0"+s); int u=t.sp[0],x=t.sp.back();
    for(int c:cs){ if(c<1+(s[0]!='0'))continue;
      for(int d=0;d<=maxd;d++){ int m=t.sz[t.side[x]]; if(c>=t.sz[0]||d>=m||(x!=u&&t.side[x]==0&&m-1-d==c))continue;
        auto pl=solve(t,{{u,c},{x,m-1-d}},t.n-2,6,3000);
        if(!pl.empty()&&isAlpha(t,pl)){printf("%s %d %d",s.c_str(),c,d);for(int v:pl)printf(" %d",v);puts("");rows_++;return;}}}}
  if((int)s.size()==L){bad++;fprintf(stderr,"NO START %s\n",s.c_str());return;}
  for(char ch='0';ch<'4';ch++){W z=s+ch;if(z.find("000")==W::npos)go(z);}}
int main(int argc,char**argv){bool A=argv[1][0]=='A';L=A?8:6;maxd=A?3:5;cs=A?vector<int>{4}:vector<int>{1,4};go("");
  fprintf(stderr,"table %c: %d starts, %d words of %d letters without a start\n",argv[1][0],rows_,bad,L);return bad!=0;}
