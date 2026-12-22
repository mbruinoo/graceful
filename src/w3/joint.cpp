// joint.cpp n [list] : all graceful lines with v on 0, deg v >= 3.  For every T and every pair of leaves (y on p, a on w), p, w, v different, p with another branch (degree 3 or more in T),
// up to symmetry: is there ONE line in which y and a each come off alone?  Then (sibling lemma, README 28) y comes off alone for every larger number of leaves on w.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U; static inline U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
int n,N; struct P{bool j=false;string s;};
struct W{int p[17],lo[17],d[17],par[17],a[17][17],ord[17],c;unordered_map<U,char> T;unordered_map<U,P> M;int f(int x){while(p[x]!=x)x=p[x];return x;}
 U hs(int y,int z){U h[17];for(int i=0;i<n;i++)h[i]=i==y?0x777:i==z?0x99999:0x1234567;for(int i=c-1;i>=0;i--){int u=ord[i];h[u]=mix(h[u]+0x9e3779b97f4a7c15ULL);if(i)h[par[u]]+=mix(h[u]*3+1);}return h[0];}
 string g(int u,int y,int z){if(u==y)return "[]";if(u==z)return "{}";vector<string>q;for(int j=0;j<d[u];j++)if(a[u][j]!=par[u])q.push_back(g(a[u][j],y,z));sort(q.begin(),q.end());string s="(";for(auto&x:q)s+=x;return s+")";}
 void leaf(){memset(d,0,sizeof d);c=0;for(int l=1;l<=N;l++){int i=lo[l];a[i][d[i]++]=i+l;a[i+l][d[i+l]++]=i;}if(d[0]<3)return;
  ord[c++]=0;par[0]=-1;for(int i=0;i<c;i++){int u=ord[i];for(int j=0;j<d[u];j++){int w=a[u][j];if(w!=par[u]){par[w]=u;ord[c++]=w;}}}
  int L[17],k=0;for(int y=1;y<n;y++)if(d[y]==1&&par[y])L[k++]=y;
  if(!T[hs(-1,-1)]){T[hs(-1,-1)]=1;for(int i=0;i<k;i++)for(int j=0;j<k;j++)if(par[L[i]]!=par[L[j]]&&d[par[L[i]]]>=3){auto&e=M[hs(L[i],L[j])];if(e.s.empty())e.s=g(0,L[i],L[j]);}}
  int A[17],m=0;for(int i=0;i<k;i++){int y=L[i],D=abs(y-par[y]);bool ok=true;for(int l=1;l<=N&&ok;l++)if(l!=D)ok=((lo[l]<y&&y<lo[l]+l)==(l>D));if(ok)A[m++]=y;}
  for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(par[A[i]]!=par[A[j]]&&d[par[A[i]]]>=3)M[hs(A[i],A[j])].j=true;}
 void rec(int l){if(!l){leaf();return;}for(int i=0;i+l<=N;i++){int x=f(i),y=f(i+l);if(x==y)continue;p[x]=y;lo[l]=i;rec(l-1);p[x]=x;}}};
int main(int c,char**v){n=atoi(v[1]);N=n-1;int Th=omp_get_max_threads();vector<W>w(Th);
 #pragma omp parallel for schedule(dynamic,1)
 for(int z=0;z<120;z++){W&x=w[omp_get_thread_num()];for(int q=0;q<n;q++)x.p[q]=q;int s[5]={0,z%2,z/2%3,z/6%4,z/24};bool ok=true;for(int q=0;q<5&&ok;q++){int l=N-q;if(s[q]+l>N||l<1){ok=false;break;}int a=x.f(s[q]),b=x.f(s[q]+l);if(a==b)ok=false;else{x.p[a]=b;x.lo[l]=s[q];}}if(ok)x.rec(N-5);}
 map<string,bool>R;unordered_map<U,P>M;for(auto&x:w)for(auto&e:x.M){auto&q=M[e.first];q.j|=e.second.j;if(q.s.empty())q.s=e.second.s;}
 long t=0,j=0;for(auto&e:M){t++;j+=e.second.j;if(!e.second.j)R[e.second.s]=1;}printf("n %d pairs %ld joint %ld not %ld\n",n,t,j,t-j);if(c>2)for(auto&e:R)puts(e.first.c_str());}
