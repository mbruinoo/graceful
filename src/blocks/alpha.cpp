// Hosts and rings: every line with a throat of every tree R on n nodes. For root r on slot s and port w at depth t (slots between w and the throat)
// prints: name (root outermost, port in [ ]) then for each s the mask of t.  "alpha n 0": only r on slot 0.   "alpha n 1": all s.
#include "lines.h"
int main(int c,char**v){int n=atoi(v[1]);bool all=atoi(v[2]);struct I{array<unsigned,16>m{};string s;};vector<unordered_map<u64,I>>M(omp_get_max_threads());
 vector<unordered_map<u64,unsigned>>dummy;
 all_lines(n,true,[&](const int*p,int th){T t;t.clear(n);int thr=0;for(int l=1;l<n;l++)t.add(p[l],p[l]+l),thr=max(thr,p[l]+1);
  // rooted at r, port w: hash = hash of r-rooted tree with w marked; computed directly
  for(int r=0;r<(all?n:1);r++){
   // marked hash: down hashes from r, then replace along the path to w
   u64 S[24];int par[24];function<u64(int,int)>dn=[&](int u,int q)->u64{par[u]=q;u64 s=1;for(int i=0;i<t.dg[u];i++)if(t.nb[u][i]!=q)s+=mx(dn(t.nb[u][i],u));S[u]=s;return mx(s);};dn(r,-1);
   for(int w=0;w<n;w++){u64 o=mx(S[w]),h=mx(S[w]^0x5555);for(int u=par[w];u>=0;u=par[u]){u64 s=S[u]-mx(o)+mx(h);o=mx(S[u]);h=mx(s);}
    I&e=M[th][h];if(e.s.empty())e.s=t.name(r,-1,w);int dp=w<thr?thr-1-w:w-thr;e.m[r]|=1u<<dp;}}});
 map<string,I>A;for(auto&m:M)for(auto&e:m){I&x=A[e.second.s];for(int i=0;i<16;i++)x.m[i]|=e.second.m[i];}
 for(auto&e:A){printf("%s",e.first.c_str());for(int s=0;s<(all?n:1);s++)printf(" %u",e.second.m[s]);puts("");}}
