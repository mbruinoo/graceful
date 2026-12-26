// every tree with at most 3 edges per node (to nmax nodes): alpha-labelling or not. trees nmax limit restarts [first size to label: then non-lobsters only]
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
int main(int c,char**v){ int nm=atoi(v[1]); long lim=atol(v[2]); int rs=atoi(v[3]),from=c>4?atoi(v[4]):3; vector<U> cur; {Tree T;T.add(-1);T.add(0);cur.push_back(canon(T));}
 for(int n=3;n<=nm;n++){ vector<vector<U>> parts(64);
  #pragma omp parallel for schedule(dynamic)
  for(int z=0;z<64;z++){ size_t a=cur.size()*z/64,b=cur.size()*(z+1)/64; for(size_t i=a;i<b;i++){Tree T=dec(cur[i],n-1); for(int x=0;x<n-1;x++)if(T.g[x].size()<3){Tree Q=T;Q.add(x);parts[z].push_back(canon(Q));}} sort(parts[z].begin(),parts[z].end()); parts[z].erase(unique(parts[z].begin(),parts[z].end()),parts[z].end()); }
  vector<U> nx; for(auto&p:parts)nx.insert(nx.end(),p.begin(),p.end()); sort(nx.begin(),nx.end()); nx.erase(unique(nx.begin(),nx.end()),nx.end()); cur.swap(nx);
  if(n<from)continue;
  int N=cur.size(); long lob=0; vector<string> bad;
  #pragma omp parallel for schedule(dynamic,64) reduction(+:lob)
  for(int i=0;i<N;i++){ Tree T=dec(cur[i],n); bool L=lobster(T); lob+=L; if(L&&from>3)continue; Solver S(T); int r=S.solve({},n<=15?4000000000L:lim,rs);
    if(r==1){ vector<char> u(n,0); for(int x=0;x<n;x++)for(int y:T.g[x])if(x<y){int s=S.f[x]+S.f[y]; if(s<0||s>n-2||u[s])r=-9; else u[s]=1;} }
    if(r!=1){ string s=string(L?"lobster ":"other ")+(r==0?"NONE(complete) ":r==-1?"undecided ":"ERROR ")+"edges"; for(int x=0;x<n;x++)for(int y:T.g[x])if(x<y)s+=" "+to_string(x)+"-"+to_string(y);
      #pragma omp critical
      bad.push_back(s);} }
  printf("n=%d trees %d lobsters %ld without: %zu\n",n,N,lob,bad.size()); for(auto&s:bad)printf("   %s\n",s.c_str()); fflush(stdout); } }
