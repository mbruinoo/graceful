// all alpha-labellings of every word of class D up to N nodes; dumps feasible (p,q); tests parity rule against them
#include "ra.h"
int main(int c,char**v){int N=atoi(v[1]),T=4;u64 viol=0;for(int n=2;n<=N;n++){u64 K=RK.cnt(n);atomic<u64>lab{0},ex{0},bad{0},none{0};mutex mu;map<pair<int,int>,int>miss;
 par(K,T,[&](int,u64 a,u64 b){for(u64 r=a;r<b;r++){W w=RK.unrank(r,n);if(w.size()<2)continue;G g;auto fl=g.strand(w,0);Sol s(g);set<pair<int,int>>F;s.leaf=[&]{if(!good(g,s.pl)){puts("BAD");exit(1);}lab++;F.insert({s.pl[fl.first],s.pl[fl.second]});return false;};s.run();if(F.empty())none++;
  int S2=g.cnt[g.side[fl.second]];for(int p=0;p<g.cnt[0];p++)for(int q=0;q<S2;q++){if(w.size()%2&&p==q)continue;bool e=exclG(w,p,q);if(e)ex++;if(e&&F.count({p,q})){bad++;lock_guard<mutex>l(mu);printf("EXCLUDED BUT MET %s %d %d\n",W2S(w).c_str(),p,q);}
   if(!e&&!F.count({p,q})&&inD(p,q,w.size()%2)){lock_guard<mutex>l(mu);miss[{min(p,q),max(p,q)}]++;}}}},8);
 printf("n=%d words %lu labellings %lu excluded pairs %lu met %lu none %lu | missed:",n,K,lab.load(),ex.load(),bad.load(),none.load());int t=0;for(auto&x:miss){t+=x.second;}printf("%d\n",t);fflush(stdout);}}
