// cover.cpp n [list] : all graceful lines with v on slot 0, trees with deg v >= 3 (no star at v).  Block line: the m-1 shortest brackets fill m neighbouring slots (a branch B, 2 <= m <= n-2),
// the bracket of length m joins B to the rest, all longer ones pass over B.  How many trees have a line in which a leaf of such a B comes off alone?
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U; static inline U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
int n,N; struct I{int m=0;/*least m of a good block*/bool any=false;string s;};
struct W{int p[17];int lo[17];unordered_map<U,I> M;int f(int x){while(p[x]!=x)x=p[x];return x;}
 void leaf(){int d[17]={0},par[17],a[17][17],ord[17],c=0;U h[17];for(int l=1;l<=N;l++){int i=lo[l];a[i][d[i]++]=i+l;a[i+l][d[i+l]++]=i;}if(d[0]<3||d[0]==N)return;
  ord[c++]=0;par[0]=-1;for(int i=0;i<c;i++){int u=ord[i];for(int j=0;j<d[u];j++){int w=a[u][j];if(w!=par[u]){par[w]=u;ord[c++]=w;}}}
  for(int i=0;i<n;i++)h[i]=0x1234567;for(int i=c-1;i>=0;i--){int u=ord[i];h[u]=mix(h[u]+0x9e3779b97f4a7c15ULL);if(i)h[par[u]]+=mix(h[u]*3+1);}
  I&e=M[h[0]];if(e.s.empty()){function<string(int)>g=[&](int u){vector<string>q;for(int j=0;j<d[u];j++)if(a[u][j]!=par[u])q.push_back(g(a[u][j]));sort(q.begin(),q.end());string s="(";for(auto&x:q)s+=x;return s+")";};e.s=g(0);}
  unsigned al=0;for(int y=1;y<n;y++)if(d[y]==1&&par[y]!=0){int L=abs(y-par[y]);bool ok=true;for(int l=1;l<=N&&ok;l++)if(l!=L)ok=((lo[l]<y&&y<lo[l]+l)==(l>L));if(ok)al|=1u<<y;}
  if(!al)return;e.any=true;int A=99,B=-1;for(int m=2;m<=n-2;m++){A=min(A,lo[m-1]);B=max(B,lo[m-1]+m-1);if(B-A!=m-1)continue;bool ok=A>0;for(int l=m+1;l<=N&&ok;l++)ok=lo[l]<A&&lo[l]+l>B;int i=lo[m],j=i+m;ok=ok&&((i<A)!=(j>B));if(ok&&(al>>A&((1u<<m)-1))&&(!e.m||m<e.m))e.m=m;}}
 void rec(int l){if(!l){leaf();return;}for(int i=0;i+l<=N;i++){int x=f(i),y=f(i+l);if(x==y)continue;p[x]=y;lo[l]=i;rec(l-1);p[x]=x;}}};
int main(int c,char**v){n=atoi(v[1]);N=n-1;int T=omp_get_max_threads();vector<W>w(T);int P=6;
 #pragma omp parallel for collapse(2) schedule(dynamic,1)
 for(int i=0;i<=1;i++)for(int j=0;j<60;j++){int s1=i,s2=j%3,s3=(j/3)%4,s4=(j/12);if(s1>1||s2>2||s3>3||s4>4)continue;W&x=w[omp_get_thread_num()];for(int q=0;q<n;q++)x.p[q]=q;int s[4]={0,s1,s2,s3};bool ok=true;
   for(int q=0;q<4&&ok;q++){int l=N-q;int a=x.f(s[q]),b=x.f(s[q]+l);if(a==b||l<1)ok=false;else{x.p[a]=b;x.lo[l]=s[q];}}
   if(!ok)continue;int l=N-4;if(l<1)continue;if(s4+l>N)continue;int a=x.f(s4),b=x.f(s4+l);if(a==b)continue;x.p[a]=b;x.lo[l]=s4;x.rec(l-1);}
 auto&M=w[0].M;for(int t=1;t<T;t++)for(auto&e:w[t].M){auto&k=M[e.first];if(k.s.empty())k.s=e.second.s;k.any|=e.second.any;if(e.second.m&&(!k.m||e.second.m<k.m))k.m=e.second.m;}
 int tot=0,any=0,cov=0;map<int,int>H;vector<string>U_;for(auto&e:M){tot++;any+=e.second.any;if(e.second.m){cov++;H[e.second.m]++;}else U_.push_back(e.second.s);}printf("n %d trees %d ready %d block %d | least m:",n,tot,any,cov);for(auto&h:H)printf(" %d:%d",h.first,h.second);puts("");if(c>2){sort(U_.begin(),U_.end());for(auto&s:U_)puts(s.c_str());}}
