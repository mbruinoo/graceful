// complete search for a word and pair with memory of failed states: tells IMPOSSIBLE or shows a labelling
// state after the sums 0..s-1: which nodes are placed, places taken, places of placed nodes that still have an unplaced neighbour, sums already used beyond s (128-bit key)
#include "exact.h"
int main(int c,char**v){u64 cap=atol(v[1]);vector<tuple<W,int,int>>J;string x;int p,q;while(cin>>x>>p>>q)J.push_back({S2W(x),p,q});mutex mu;atomic<u64>im{0},ok{0};par(J.size(),c>2?atoi(v[2]):4,[&](int,u64 a,u64){auto&[w,p,q]=J[a];bool r=false;u64 st=0;
  // the four forms of the question (word reversed, places from the top) with growing caps; the last round has no cap
  for(u64 lim:{200ull,1000ull,5000ull,30000ull,200000ull,2000000ull,~0ull}){bool fin=false;for(int form=0;form<4&&!fin;form++){W z=form&1?rev(w):w;int P=form&1?q:p,Q=form&1?p:q;G g;auto fl=g.strand(z,0);if(form&2){P=g.cnt[0]-1-P;Q=g.cnt[g.side[fl.second]]-1-Q;}Ex E(g,cap);E.limit=lim;E.S.require(fl.first,P);E.S.require(fl.second,Q);r=E.rec(0);st+=E.st;if(r&&(!good(g,E.S.pl)||E.S.pl[fl.first]!=P||E.S.pl[fl.second]!=Q))abort();if(r||!E.out)fin=true;}if(fin)break;}
  lock_guard<mutex>l(mu);(r?ok:im)++;if(!r||c>3)printf("%s %s %d %d (%lu states)\n",r?"labelled":"IMPOSSIBLE",W2S(w).c_str(),p,q,st);fflush(stdout);},1);fprintf(stderr,"labelled %lu impossible %lu\n",ok.load(),im.load());}
