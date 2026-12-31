// Final check: sees only the edges (lo.bin, hi.bin) and the given tree (tree.txt).
// numbers 0..N once each, lengths 1..N once each, an alpha-labelling (a border n0), connected, and the tree is the given one.
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <algorithm>
#include <functional>
using namespace std; typedef vector<vector<pair<int,long>>> G;
static void need(bool b,const char*s){ if(!b){ printf("WRONG: %s\n",s); exit(1);} }
static string canon(const G&g){ string best; int n=g.size();
  function<string(int,int)> f=[&](int v,int p){ vector<string> c; for(auto&e:g[v]) if(e.first!=p) c.push_back(to_string(e.second)+f(e.first,v)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")"; };
  for(int r=0;r<n;r++){ string s=f(r,-1); if(best.empty()||s<best) best=s; } return best; }
int main(int c,char**v){ string d=v[1]; FILE*f=fopen((d+"/tree.txt").c_str(),"r"); long N; int n,m; need(fscanf(f,"%ld %d %d",&N,&n,&m)==3,"file");
  G want(n); long tot=0; for(int i=0;i<m;i++){ int a,b; long l; need(fscanf(f,"%d %d %ld",&a,&b,&l)==3,"file"); want[a].push_back({b,l}); want[b].push_back({a,l}); tot+=l; } fclose(f); need(tot==N,"total");
  vector<int> a(N+1),b(N+1); for(int s=0;s<2;s++){ f=fopen((d+(s?"/hi.bin":"/lo.bin")).c_str(),"rb"); need((long)fread(s?b.data():a.data(),4,N+1,f)==N,"number of edges"); fclose(f); }
  vector<char> len(N+1); vector<int> dg(N+1); long mx=-1,mn=N+1;
  for(long i=0;i<N;i++){ long x=min(a[i],b[i]),y=max(a[i],b[i]); need(x>=0&&y<=N&&x<y,"range"); need(!len[y-x],"a length twice"); len[y-x]=1; dg[x]++; dg[y]++; mx=max(mx,x); mn=min(mn,y); }
  need(mx<mn,"no border: not an alpha-labelling"); for(long i=0;i<=N;i++) need(dg[i]>0,"a number without edge");
  vector<long> st(N+2); for(long i=0;i<=N;i++) st[i+1]=st[i]+dg[i]; vector<int> ad(2*N); { vector<long> p(st.begin(),st.end()-1); for(long i=0;i<N;i++){ ad[p[a[i]]++]=b[i]; ad[p[b[i]]++]=a[i]; } }
  vector<int> id(N+1,-1); vector<long> sp; for(long i=0;i<=N;i++) if(dg[i]!=2){ id[i]=sp.size(); sp.push_back(i);} need((int)sp.size()==n,"number of leaves and branch nodes");
  G got(n); vector<char> seen(N+1); long cnt=0; for(long s:sp){ seen[s]=1; cnt++; } int stretches=0;
  for(long s:sp) for(long e=st[s];e<st[s+1];e++){ long p=s,x=ad[e],l=1; while(dg[x]==2){ if(!seen[x]){seen[x]=1;cnt++;} long y=ad[st[x]]==p?ad[st[x]+1]:ad[st[x]]; p=x; x=y; l++; } got[id[s]].push_back({id[x],l}); stretches++; }
  need(cnt==N+1,"a separate cycle"); need(stretches==2*m,"stretches");
  // connected: n nodes, m=n-1 stretches, reached from one
  vector<char> r(n); vector<int> q{0}; r[0]=1; for(size_t i=0;i<q.size();i++) for(auto&e:got[q[i]]) if(!r[e.first]){ r[e.first]=1; q.push_back(e.first);} need((int)q.size()==n&&m==n-1,"not a tree");
  need(canon(got)==canon(want),"another tree"); printf("RIGHT: N=%ld, border %ld, the given tree\n",N,mn); }
