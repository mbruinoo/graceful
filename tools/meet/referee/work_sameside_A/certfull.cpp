#include "common.h"
// Writer's table of explicit labellings for 14 to 30 nodes: each checked from the definition; then: is every (word, node, place) of the theorem there?
int main(int ac,char**a){ifstream f(a[1]);string l;long rd=0,wr=0;unordered_map<string,vector<u64>> H;while(getline(f,l)){size_t k=l.find(" : ");if(k==string::npos||l[k+3]=='o')continue;string w=l.substr(0,l.find(' '));Tree T(w);istringstream i(l.substr(k+3));vector<int>p;int x;while(i>>x)p.push_back(x);rd++;if((int)p.size()!=T.n||!isalpha_lab(T,p)){wr++;continue;}
  string r(w.rbegin(),w.rend());bool rev=r<w;Tree R(r);auto&h=H[rev?r:w];h.resize(T.n);for(int v=0;v<T.n;v++){int s=T.L-1-T.step[v],y=rev?(T.isleaf[v]?R.leafof[s]:s):v,z=T.sz[T.side[v]];h[y]|=1ull<<p[v]|1ull<<(z-1-p[v]);}}
 printf("labellings %ld wrong %ld\n",rd,wr);
 for(int n=14;n<=30;n++){long q=0,m=0,e=0,b=0;for(auto&w:words(n)){string r(w.rbegin(),w.rend());if(r<w)continue;Tree T(w);
   // trees of the theorem: word starts and ends with 1 or 01 ... up to the other ways of writing the same tree; here every word
   int d=0,lo=-1;for(int v=0;v<n;v++)if(T.adj[v].size()==2)d++,lo=v;if(d!=1)lo=-1;auto it=H.find(w);for(int v=0;v<n;v++)for(int t=0;t<T.sz[T.side[v]];t++){bool h=it!=H.end()&&(it->second[v]>>t&1);if(v==lo&&(t&1)){e++;if(h)b++;continue;}q++;if(!h){m++;if(m<3)printf("   missing %s v%d t%d\n",w.c_str(),v,t);}}}
  printf("n=%d asked %ld missing %ld excepted %ld (found there: %ld)\n",n,q,m,e,b);}}
