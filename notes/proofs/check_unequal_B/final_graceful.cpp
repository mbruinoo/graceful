// Final check, written new: sees only the edges (lo.bin, hi.bin: two int32 per edge) and the given tree (tree.txt: N, nodes, stretches; then "a b length").
// numbers 0..N once each, lengths 1..N once each, and the graph is the given tree (rooted canonical form, all roots).
#include <cstdio>
#include <cstdlib>
#include <map>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
typedef vector<vector<pair<int,long>>> G;
void bad(const char*s){ printf("WRONG: %s\n",s); exit(1); }
map<vector<pair<long,int>>,int> ids;
int code(const G&g,int v,int p){ vector<pair<long,int>> c; for(auto&e:g[v]) if(e.first!=p) c.push_back({e.second,code(g,e.first,v)}); sort(c.begin(),c.end()); return ids.emplace(c,(int)ids.size()).first->second; }
vector<int> codes(const G&g){ vector<int> r; for(size_t v=0;v<g.size();v++) r.push_back(code(g,v,-1)); sort(r.begin(),r.end()); return r; }
int main(int c,char**v){ string d=v[1]; FILE*f=fopen((d+"/tree.txt").c_str(),"r"); long N; int n,m; if(!f||fscanf(f,"%ld %d %d",&N,&n,&m)!=3) bad("file");
  G T(n); long sum=0; for(int i=0;i<m;i++){ int a,b; long l; if(fscanf(f,"%d %d %ld",&a,&b,&l)!=3) bad("file"); T[a].push_back({b,l}); T[b].push_back({a,l}); sum+=l; } fclose(f); if(sum!=N||m!=n-1) bad("tree file");
  vector<int> e[2]; for(int s=0;s<2;s++){ e[s].resize(N+1); f=fopen((d+(s?"/hi.bin":"/lo.bin")).c_str(),"rb"); if((long)fread(e[s].data(),4,N+1,f)!=N) bad("number of edges"); fclose(f); }
  vector<int> deg(N+1); vector<bool> len(N+1); long crossing=0;
  for(long i=0;i<N;i++){ long a=e[0][i],b=e[1][i]; if(a<0||b<0||a>N||b>N||a==b) bad("range"); long l=labs(a-b); if(len[l]) bad("a length twice"); len[l]=true; deg[a]++; deg[b]++; }
  vector<long> st(N+2); for(long i=0;i<=N;i++){ if(!deg[i]) bad("a number not used"); st[i+1]=st[i]+deg[i]; }
  vector<int> ad(2*N); { auto p=st; for(long i=0;i<N;i++){ ad[p[e[0][i]]++]=e[1][i]; ad[p[e[1][i]]++]=e[0][i]; } }
  vector<int> id(N+1,-1); int s=0; for(long i=0;i<=N;i++) if(deg[i]!=2) id[i]=s++; if(s!=n) bad("number of leaves and branch nodes");
  G got(n); long walked=0; for(long i=0;i<=N;i++) if(id[i]>=0) for(long j=st[i];j<st[i+1];j++){ long p=i,x=ad[j],l=1; while(id[x]<0){ long y=ad[st[x]]==p?ad[st[x]+1]:ad[st[x]]; p=x; x=y; l++; } got[id[i]].push_back({id[x],l}); walked+=l; }
  if(walked!=2*N) bad("edges outside the stretches");
  vector<bool> in(n); vector<int> q{0}; in[0]=true; for(size_t i=0;i<q.size();i++) for(auto&x:got[q[i]]) if(!in[x.first]){ in[x.first]=true; q.push_back(x.first); } if((int)q.size()!=n) bad("not connected");
  if(codes(got)!=codes(T)) bad("another tree");
  printf("RIGHT: graceful, N=%ld, the given tree\n",N); }
