// random entries "possible" of the table T24: tabcheck T n count seed > list for exactA (every one should come back labelled)
#include "base.h"
int main(int c,char**v){TB.load(v[1]);int n=atoi(v[2]);mt19937 r(atoi(v[4]));for(int z=0;z<atoi(v[3]);){W w=RK.unrank(((u64)r()<<20^r())%RK.cnt(n),n);G g;auto f=g.strand(w,0);int p=r()%g.cnt[0],q=r()%g.cnt[g.side[f.second]];if(!TB.get(w.data(),w.size(),n,p,q))continue;printf("%s %d %d\n",W2S(w).c_str(),p,q);z++;}}
