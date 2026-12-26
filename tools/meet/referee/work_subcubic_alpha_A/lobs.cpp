// every lobster with at most 3 edges per node on exactly n nodes, from words, one per tree. lobs n limit restarts
#include "solver.hpp"
#include <chrono>
typedef unsigned long long U;
// code: 1 on entering a node, 0 on leaving; rooted at the centre
static U enc(const Tree&T,int v,int p,int&len){ pair<int,U> k[4];int m=0; for(int u:T.g[v])if(u!=p){int l;U c=enc(T,u,v,l);k[m++]={l,c};} sort(k,k+m); U r=1;len=1; for(int i=m-1;i>=0;i--){r=(r<<k[i].first)|k[i].second;len+=k[i].first;} r<<=1;len++; return r;}
static U canon(const Tree&T){ int n=T.n; vector<int> d(n),q; for(int i=0;i<n;i++){d[i]=T.g[i].size();if(d[i]<=1)q.push_back(i);} int left=n; size_t h=0; vector<char> rm(n,0);
  while(left>2){ size_t e=q.size(); for(;h<e;h++){int v=q[h];rm[v]=1;left--; for(int u:T.g[v])if(!rm[u]&&--d[u]==1)q.push_back(u);} }
  U b=0; for(int i=0;i<n;i++)if(!rm[i]){int l;b=max(b,enc(T,i,-1,l));} return b; }
static Tree dec(U c,int n){ Tree T; vector<int> st; for(int i=2*n-1;i>=0;i--){ if(c>>i&1){int v=T.add(st.empty()?-1:st.back());st.push_back(v);} else st.pop_back(); } return T; }
static bool lobster(const Tree&T){ int n=T.n; vector<int> d(n);vector<char> rm(n,0); for(int i=0;i<n;i++)d[i]=T.g[i].size();
  for(int r=0;r<2;r++){ vector<int> l; for(int i=0;i<n;i++)if(!rm[i]&&d[i]<=1)l.push_back(i); for(int v:l){rm[v]=1;for(int u:T.g[v])d[u]--;} }
  for(int i=0;i<n;i++)if(!rm[i]&&d[i]>2)return false; return true; }
static void gen(string&w,int left,vector<string>&o){ // left = nodes still to place on the spine and branches
  if(left==0){ if(w.back()=='0'||w.back()=='L')o.push_back(w); return; }
  const char*L="0LPC"; for(int i=0;i<4;i++){ if(left<i+1||(w.empty()&&i>1))continue; w.push_back(L[i]); gen(w,left-i-1,o); w.pop_back(); } }
int main(int c,char**v){ int n=atoi(v[1]); long lim=atol(v[2]); int rs=atoi(v[3]); vector<string> o; string w; gen(w,n-2,o); vector<pair<U,string>> k(o.size());
 #pragma omp parallel for
 for(size_t i=0;i<o.size();i++){int e,t; k[i]={canon(wordTree(o[i],true,true,e,t)),o[i]};}
 sort(k.begin(),k.end()); k.erase(unique(k.begin(),k.end(),[](auto&a,auto&b){return a.first==b.first;}),k.end()); int N=k.size(); long ok=0;
 #pragma omp parallel for schedule(dynamic,64) reduction(+:ok)
 for(int i=0;i<N;i++){ int e,t; Tree T=wordTree(k[i].second,true,true,e,t); Solver S(T); int r=S.solve({},lim,rs);
  if(r==1){ vector<char> u(n,0); for(int x=0;x<n;x++)for(int y:T.g[x])if(x<y){int s=S.f[x]+S.f[y]; if(s<0||s>n-2||u[s])r=-9; else u[s]=1;} }
  if(r==1)ok++; else {
   #pragma omp critical
   printf("   n=%d not found: %s (%d)\n",n,k[i].second.c_str(),r);} }
 printf("n=%d lobsters %d alpha found and checked %ld\n",n,N,ok); }
