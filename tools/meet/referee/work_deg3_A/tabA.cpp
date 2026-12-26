// tables to N nodes: complete search to N0, then blocks and cuts from smaller entries; what the statement promises at >= 22 and is left goes to stdout
#include "base.h"
int main(int c,char**v){sides();int N=atoi(v[1]),N0=atoi(v[2]);for(int i=4;i<c;i++)PC.load(v[i],28);TB.N=0;TB.T.resize(N+1);TB.T[1]={{{1}}};TB.N=1;
 for(int n=2;n<=N;n++){u64 K=RK.cnt(n);TB.T[n].assign(K,{0});atomic<u64>open{0},ex{0},asked{0},hole{0};mutex mu;
  par(K,4,[&](int,u64 a,u64 b){for(u64 r=a;r<b;r++){W w=RK.unrank(r,n);int L=w.size();auto&F=TB.T[n][r];
   if(n<=N0){G g;auto fl=g.strand(w,0);Sol s(g);s.sumprune=true;s.leaf=[&]{if(!good(g,s.pl))abort();int p=s.pl[fl.first];F[p]|=1u<<s.pl[fl.second];return false;};s.run();continue;}
   G g;auto fl=g.strand(w,0);int A=g.cnt[0],B=g.cnt[g.side[fl.second]];array<u64,Tab::NP> nd;nd.fill(0);for(int p=0;p<Tab::NP&&p<A;p++){nd[p]=(1ull<<B)-1;if(L&1)nd[p]&=~(1ull<<p);}auto all=nd;whole(w.data(),L,n,nd);for(int p=0;p<Tab::NP;p++)F[p]=all[p]&~nd[p];
   if(n>=22){for(int p=0;p<5;p++)for(int q=p;q<B;q++)if(inD(p,q,L&1)){asked++;bool have=F[p]>>q&1;bool x=exclG(w,p,q);ex+=x;if(have&&x){printf("CONTRADICTION %s %d %d\n",W2S(w).c_str(),p,q);}if(!have&&!x){open++;lock_guard<mutex>l(mu);printf("%s %d %d\n",W2S(w).c_str(),p,q);}}}
   else for(int p=0;p<Tab::NP;p++)hole+=__builtin_popcountll(nd[p]);}},32);
  TB.N=n;fprintf(stderr,"n=%d words %lu asked %lu excluded %lu left %lu (small: not shown %lu)\n",n,K,asked.load(),ex.load(),open.load(),hole.load());}
 TB.save(v[3]);}
