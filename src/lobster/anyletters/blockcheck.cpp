// Sample of the block table: picks "possible" entries (x, y, s, p, q, state) at random and looks for the block with the separate search of small_solver.h, which tests what it finds.
// Also picks "impossible" entries and checks that a short search finds nothing.   usage: blockcheck BLOCKS states seed seconds
#include "tabs.h"
#include <chrono>
#include "small_solver.h"
int main(int c,char**v){Tabs T;T.states(v[2]);T.load(v[1]);mt19937 g(atoi(v[3]));double lim=atof(v[4]);auto t0=chrono::steady_clock::now();long yes=0,open=0,no=0,wrong=0;vector<array<int,2>> xy;for(int x=0;x<T.N;x++)for(int y=0;y<T.N;y++)if(T.wn[x]+T.wn[y]<=16&&T.get(x,y,0))xy.push_back({x,y});printf("pairs x,y %zu\n",xy.size());
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<lim){auto&z=xy[g()%xy.size()];int s=g()&1;const u64*e=T.get(z[0],z[1],s);int s2=(s+T.ws[z[0]].size()+T.ws[z[1]].size())&1;Two F(T.ws[z[0]],T.ws[z[1]],s,g);for(int k=0;k<40;k++){int p=g()%J,q=g()%J,i=g()%T.W.size();if(T.W[i][0]!=s2)continue;if(e[p*J+q]>>i&1){bool y=false;for(long l=300;l<=300000&&!y;l*=5)y=F.run(p,q,T.W[i][1],T.W[i][2],l,10);y?yes++:open++;if(!y)printf("open %s %s s%d (%d,%d) (%d,%d)\n",T.ws[z[0]].c_str(),T.ws[z[1]].c_str(),s,p,q,T.W[i][1],T.W[i][2]);}else if(g()%4==0){if(F.run(p,q,T.W[i][1],T.W[i][2],2000,2)){wrong++;printf("found though marked impossible\n");}else no++;}}}
 printf("possible entries sampled %ld, block found and tested %ld, open %ld; impossible entries sampled %ld, found %ld\n",yes+open,yes,open,no+wrong,wrong);}
