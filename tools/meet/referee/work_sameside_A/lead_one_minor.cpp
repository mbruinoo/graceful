#include "lns.h"
// The theorem's table, no joins: every word of the class (covers every tree of the class), every node, every place; walk in the labellings only.
vector<string> words1(int n){vector<string>o;string s;function<void(int)> g=[&](int k){if(k==0){int c[2]={0,0};for(int i=1;i+1<(int)s.size();i++)if(s[i]==(char)48)c[i&1]++;if(min(c[0],c[1])==1)o.push_back(s);return;}if(k>=2){s+=(char)49;g(k-2);s.pop_back();}s+=(char)48;g(k-1);s.pop_back();};g(n);return o;}
int main(int ac,char**a){int n0=atoi(a[1]),n1=atoi(a[2]),K=atoi(a[3]);
 for(int n=n0;n<=n1;n++){auto ws=words1(n);long wc=0,req=0,found=0,miss=0,exc=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:wc,req,found,miss,exc)
  for(size_t i=0;i<ws.size();i++){string w=ws[i],rv(w.rbegin(),w.rend());if(rv<w)continue;wc++;Tree T(w);Rng r{i*104729+n+88172645463325252ull};
   int d2=0,lone=-1;for(int v=0;v<n;v++)if(T.adj[v].size()==2)d2++,lone=v; if(d2!=1)lone=-1;
   vector<vector<int>> hit(n);for(int v=0;v<n;v++)hit[v].assign(T.sz[T.side[v]],0);
   auto mark=[&](const vector<int>&p){for(int v=0;v<n;v++){hit[v][p[v]]=1;hit[v][hit[v].size()-1-p[v]]=1;}};
   Lns D(T,r); for(int v=0;v<n;v++)for(int t=0;t<(int)hit[v].size();t++){ if(v==lone&&(t&1)){exc++;continue;} req++; bool ok=hit[v][t]; long mv=20000;
     for(int k=0;k<K&&!ok;k++,mv*=2){ if(k)D.zig(); if(D.find(v,t,-1,-1,mv,k%2?1.0:0.5,[&](vector<int>&p){mark(p);})){ if(!isalpha_lab(T,D.pl)||D.pl[v]!=t){puts("WRONG");exit(1);} mark(D.pl);ok=true;} ok|=hit[v][t]; }
     if(ok)found++;else{miss++;
     #pragma omp critical
     printf("  not found: %s node %d (step %d%s) place %d\n",w.c_str(),v,T.step[v]+1,T.isleaf[v]?" leaf":"",t);} }
   for(int t=1;lone>=0&&t<(int)hit[lone].size();t+=2)if(hit[lone][t]){puts("EXCEPTION BROKEN");exit(1);} }
  printf("n=%d words up to mirror image %ld: (node,place) asked %ld found %ld not found %ld; excepted (lone bare node, odd place) %ld\n",n,wc,req,found,miss,exc);fflush(stdout);}}
