// rulek.cpp : rule R(k,l): with the pinned nodes in place, the arcs of sums 0..k-1 and n-2..n-1-l can be placed (from the
// definition), and the balance rule, with everything placed so far pinned, can still hold.
// stdin: lines of survey output; argv: list of k,l pairs.  Out: per kind of u and rule: requests allowed, of these false.
#include "core.h"
struct Ends:Solver{ using Solver::Solver; long long cnt=0; bool dfs(int k,int l){ // place lowest k sums, highest l sums
    int s=-1; for(int a=0;a<k;a++) if(!used[a]){s=a;break;} if(s<0) for(int a=n-2;a>n-2-l;a--) if(!used[a]){s=a;break;}
    if(!balance()) return false; if(s<0){ return Bal::ok(T,pos);} vector<Opt> A; opts(s,A,1000000);
    for(auto&o:A){ put(o.u,o.p); bool g=false; if(o.v<0) g=dfs(k,l); else if(can(o.v,o.q)){put(o.v,o.q); g=dfs(k,l); take(o.v);} take(o.u); if(g) return true; } return false; }
  bool allow(const vector<int>&pin,int k,int l){ clear(); for(int v=0;v<n;v++) if(pin[v]>=0){ if(!can(v,pin[v])) return false; put(v,pin[v]); } return dfs(k,l);} };
int main(int argc,char**argv){ vector<pair<int,int>> R; bool list=getenv("LIST")!=0; for(int i=1;i<argc;i++){int a,b;sscanf(argv[i],"%d,%d",&a,&b);R.push_back({a,b});}
  char nm[8192]; int d,f; unsigned long long b,s; map<string,vector<long long>> C; map<string,long long> tr; while(scanf("%8191s %d %d %llx %llx",nm,&d,&f,&b,&s)==5){ if(d>2) continue; int u=-1; Tree T=Tree::parse(nm,&u); if(T.ad[u].size()==1) continue; bool L=false; for(int w:T.ad[u]) if(w!=0&&T.ad[w].size()==1)L=true; string k=L?"beside_leaf":"stalled"; auto&c=C[k]; c.resize(R.size()); tr[k]+=__builtin_popcountll(s);
    Ends S(T); vector<int> pin(T.n,-1); for(int t=0;t<f;t++) if((b&~s)>>t&1){ pin.assign(T.n,-1); pin[u]=0; pin[0]=t; for(size_t i=0;i<R.size();i++) if(S.allow(pin,R[i].first,R[i].second)){ c[i]++; if(list&&i+1==R.size()) printf("X %s %d %d\n",nm,f,t);} else if(i+1<R.size()&&R[i+1].first>=R[i].first&&R[i+1].second>=R[i].second) break; } }
  for(auto&[k,c]:C){ printf("%s true %lld false-allowed:",k.c_str(),tr[k]); for(size_t i=0;i<R.size();i++) printf(" R(%d,%d)=%lld",R[i].first,R[i].second,c[i]); puts(""); } }
