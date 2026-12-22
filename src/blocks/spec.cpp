// Spectrum: for every rooted tree (B,w) on m nodes the set of slots t that w takes in a graceful line of B alone (= depths at which B can be a block).
// usage: spec m > file    each row: name degree_of_w mask(bit t)
#include "lines.h"
int main(int c,char**v){int n=atoi(v[1]);struct I{unsigned m=0;int d;string s;};vector<unordered_map<u64,I>>M(omp_get_max_threads());
 all_lines(n,false,[&](const int*p,int th){T t;t.clear(n);for(int l=1;l<n;l++)t.add(p[l],p[l]+l);u64 H[24];t.roots(H);for(int r=0;r<n;r++){I&e=M[th][H[r]];if(e.s.empty())e.s=t.name(r,-1),e.d=t.dg[r];e.m|=1u<<r;}});
 map<string,I>A;for(auto&m:M)for(auto&e:m){I&x=A[e.second.s];x.m|=e.second.m;x.d=e.second.d;}
 for(auto&e:A)printf("%s %d %u\n",e.first.c_str(),e.second.d,e.second.m);}
