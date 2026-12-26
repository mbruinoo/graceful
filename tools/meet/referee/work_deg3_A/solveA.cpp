// direct search for given words and pairs; every labelling tested from the definition; "impossible" only after a complete search
// solveA steps rounds T < list ; prints lines not settled:  "IMPOSSIBLE w p q" or "OPEN w p q"
#include "ra.h"
int main(int c,char**v){long lim=atol(v[1]);int rounds=atoi(v[2]);int secs=atoi(v[3]);vector<tuple<W,int,int>>J;string x;int p,q;while(cin>>x>>p>>q)J.push_back({S2W(x),p,q});mt19937 sh(1);atomic<u64>ok{0},im{0},op{0},ps{0};mutex mu;auto t0=chrono::steady_clock::now();
 atomic<u64>notrun{0};par(J.size(),4,[&](int,u64 a,u64 b){for(u64 r=a;r<b;r++){if(chrono::steady_clock::now()-t0>chrono::seconds(secs)){notrun++;lock_guard<mutex>l(mu);printf("NOTRUN %s %d %d\n",W2S(get<0>(J[r])).c_str(),get<1>(J[r]),get<2>(J[r]));continue;}
   auto&[w,p,q]=J[r];int L=w.size();bool done=false,imp=false;mt19937 rg(r+1);
   for(int k=0;k<rounds&&!done&&!imp;k++)for(int form=0;form<4&&!done&&!imp;form++){W z=form&1?rev(w):w;int P=form&1?q:p,Q=form&1?p:q;G g;auto fl=g.strand(z,0);int A=g.cnt[0],B=g.cnt[g.side[fl.second]];if(form&2){P=A-1-P;Q=B-1-Q;}
     Sol s(g);s.rng=&rg;s.limit=lim<<min(k,30);s.require(fl.first,P);s.require(fl.second,Q);s.leaf=[&]{if(!good(g,s.pl)||s.pl[fl.first]!=P||s.pl[fl.second]!=Q)abort();done=true;return true;};s.run();if(!done&&!s.stop)imp=true;}
   if(done)ok++;else{if(imp)im++;else op++;lock_guard<mutex>l(mu);printf("%s %s %d %d\n",imp?"IMPOSSIBLE":"OPEN",W2S(w).c_str(),p,q);fflush(stdout);}(void)L;}},1);
 fprintf(stderr,"asked %lu labelled %lu impossible %lu open %lu not run %lu\n",J.size(),ok.load(),im.load(),op.load(),notrun.load());}
