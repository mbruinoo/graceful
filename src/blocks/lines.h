// Shared: every graceful line of every tree on n nodes (slots 0..n-1), in parallel; rooted-tree hashes for all roots at once; names.
#pragma once
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;typedef unsigned long long u64;
static inline u64 mx(u64 x){x+=0x9e3779b97f4a7c15ull;x=(x^(x>>30))*0xbf58476d1ce4e5b9ull;x=(x^(x>>27))*0x94d049bb133111ebull;return x^(x>>31);}
struct T{int n;int dg[24];int nb[24][24];void clear(int m){n=m;for(int i=0;i<m;i++)dg[i]=0;}void add(int a,int b){nb[a][dg[a]++]=b;nb[b][dg[b]++]=a;}
 // hash of the tree hung at u seen from q
 u64 down(int u,int q,u64*S)const{u64 s=1;for(int i=0;i<dg[u];i++)if(nb[u][i]!=q)s+=mx(down(nb[u][i],u,S));S[u]=s;return mx(s);}
 void up(int u,int q,u64 above,const u64*S,u64*H)const{u64 full=S[u]+(q>=0?mx(above):0);H[u]=mx(full);for(int i=0;i<dg[u];i++){int w=nb[u][i];if(w!=q)up(w,u,mx(full-mx(mx(S[w]))),S,H);}}
 void roots(u64*H)const{u64 S[24];down(0,-1,S);up(0,-1,0,S,H);}
 string name(int u,int q,int mark=-1)const{vector<string>s;for(int i=0;i<dg[u];i++)if(nb[u][i]!=q)s.push_back(name(nb[u][i],u,mark));sort(s.begin(),s.end());string o=u==mark?"[":"(";for(auto&x:s)o+=x;return o+(u==mark?"]":")");}};
static T parse(const string&s,int*mark=0){T t;int st[64],k=0,c=0;t.clear(0);for(char ch:s){if(ch=='('||ch=='['){t.dg[c]=0;if(k)t.add(st[k-1],c);if(ch=='['&&mark)*mark=c;st[k++]=c++;}else k--;}t.n=c;return t;}
// f(p, thread): bracket of length l is p[l] .. p[l]+l. If al, only lines with a throat (gap before slot thr, thr = number of low slots).
static void all_lines(int n,bool al,function<void(const int*,int)>f){int N=n-1;vector<array<int,3>>jb;for(int a=0;a<2;a++)for(int b=0;b<3;b++)for(int c=0;c<4;c++)jb.push_back({a,b,c});
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t z=0;z<jb.size();z++){int th=omp_get_thread_num(),p[24],uf[25][24];
  function<void(int,int,int)>rec=[&](int l,int lo,int hi){if(l==0){f(p,th);return;}for(int i=0;i+l<=N;i++){int nl=max(lo,i),nh=min(hi,i+l);if(al&&nl>=nh)continue;int a=uf[l+1][i],b=uf[l+1][i+l];if(a==b)continue;p[l]=i;for(int k=0;k<n;k++)uf[l][k]=uf[l+1][k]==b?a:uf[l+1][k];rec(l-1,nl,nh);}};
  for(int k=0;k<n;k++)uf[N+1][k]=k;p[N]=0;for(int k=0;k<n;k++)uf[N][k]=k==N?0:k;bool ok=true;int lo=0,hi=N;for(int q=0;q<3&&ok;q++){int l=N-1-q,i=jb[z][q];if(l<=0){if(i)ok=false;continue;}if(i+l>N){ok=false;break;}int a=uf[l+1][i],b=uf[l+1][i+l];if(a==b){ok=false;break;}p[l]=i;lo=max(lo,i);hi=min(hi,i+l);if(al&&lo>=hi){ok=false;break;}for(int k=0;k<n;k++)uf[l][k]=uf[l+1][k]==b?a:uf[l+1][k];}
  if(ok)rec(max(0,N-4),lo,hi);}}
