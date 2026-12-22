// pairs.cpp N0 N1 : for every branch with root b and one more marked node q: all pairs (slot of b, place of q) over all labellings with a gap. DEG=D as in sets.cpp.
// Output: name (* = q) far near dist J B : J = pairs reached, B = pairs allowed by the balance rule with both nodes held, bit = slot*(nodes on q's side) + place of q, hexadecimal.
// Places count from outside on each side.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
using namespace std; typedef uint64_t u64; typedef uint32_t u32;
static inline u64 F(u64 x){x+=0x9e3779b97f4a7c15ull;x=(x^(x>>30))*0xbf58476d1ce4e5b9ull;x=(x^(x>>27))*0x94d049bb133111ebull;return x^(x>>31);}
const u64 MK=0x1234567890abcdefull; // added to the sum of a marked node
struct R{string nm;int far;u64 sum,h;u64 J,B;bool leaf;int base;}; int DG=99;
struct Tab{vector<u64>k;vector<int>v;u64 m;void make(vector<R>&T){u64 z=16;while(z<4*T.size())z<<=1;m=z-1;k.assign(z,0);v.assign(z,-1);for(size_t i=0;i<T.size();i++){u64 p=T[i].h&m;while(v[p]>=0)p=(p+1)&m;k[p]=T[i].h;v[p]=i;}}
  int get(u64 h){u64 p=h&m;while(k[p]!=h){if(v[p]<0){return -1;}p=(p+1)&m;}return v[p];}};
vector<R> U[24],V[24];Tab TU[24],TV[24]; // unmarked, marked
struct Ref{int n,i;};
void gen(int n){vector<Ref> c;struct G{vector<Ref>&c;int n;void out(int far0,const R*mk,bool self){R r;r.sum=self?MK:0;r.nm=self?"(*":"(";int near=0;if(mk){r.nm+=mk->nm;r.sum+=mk->h;near+=mk->far;}for(auto&x:c){R&t=U[x.n][x.i];r.nm+=t.nm;r.sum+=t.h;near+=t.far;}r.nm+=")";r.far=n-near;r.h=F(r.sum);r.J=r.B=0;r.leaf=self?c.empty():mk?mk->leaf:false;
      u64 q=0;(void)q;r.base=-1;(self||mk?V[n]:U[n]).push_back(r);}
    void go(int rest,int mn,int mi,const R*mk,bool self,int cap){if(!rest){out(0,mk,self);return;}if((int)c.size()>=cap)return;for(int k=min(mn,rest);k>=1;k--)for(int i=(k==mn?mi:(int)U[k].size()-1);i>=0;i--){c.push_back({k,i});go(rest-k,k,i,mk,self,cap);c.pop_back();}}}g{c,n};
  int cap=DG-1;g.go(n-1,n-1,n>1?(int)U[n-1].size()-1:0,0,false,cap);g.go(n-1,n-1,n>1?(int)U[n-1].size()-1:0,0,true,cap);
  for(int k=1;k<n;k++)for(size_t i=0;i<V[k].size();i++){R mk=V[k][i];int rest=n-1-k;g.go(rest,max(rest,1),rest>0?(int)U[rest].size()-1:0,&mk,false,cap-1);}
  TU[n].make(U[n]);TV[n].make(V[n]);}
static inline void orr(u64&r,u64 b){if(!(r&b)){
#pragma omp atomic
  r|=b;}}
struct W{int n,f,g;int dg[24];int ei[24],ej[24];int root[24];
  void hashes(int N,int st,int d[],int a[][24],int skip,int mark,u64*h){ // hash of the tree (without node skip) from every root
    int q[24],p[24];u64 s[24],dn[24];q[0]=st;p[st]=-1;int m=1;for(int i=0;i<m;i++){int u=q[i];s[u]=u==mark?MK:0;for(int k=0;k<d[u];k++){int w=a[u][k];if(w!=p[u]&&w!=skip){p[w]=u;q[m++]=w;}}}
    for(int i=m-1;i>0;i--){int u=q[i];dn[u]=F(s[u]);s[p[u]]+=dn[u];}for(int i=0;i<m;i++){int u=q[i];if(i)s[u]+=F(s[p[u]]-dn[u]);h[u]=F(s[u]);}}
  void done(){int d[24]={0},a[24][24];for(int s=0;s<n-1;s++){int x=ei[s],y=f+ej[s];a[x][d[x]++]=y;a[y][d[y]++]=x;}
    u64 h[24];for(int q=0;q<n;q++){hashes(n,0,d,a,-1,q,h);int sq=q<f?f:g,pq=q<f?q:q-f;for(int u=0;u<n;u++)if(u!=q&&d[u]<DG){int i=TV[n].get(h[u]);orr(V[n][i].J,1ull<<((u<f?u:u-f)*sq+pq));}}}
  void rec(int k){if(k==n-1){done();return;}int s=k&1?n-2-k/2:k/2;for(int i=max(0,s-g+1);i<=min(f-1,s);i++){int j=s-i,x=i,y=f+j;while(root[x]>=0)x=root[x];while(root[y]>=0)y=root[y];if(dg[i]>=DG||dg[f+j]>=DG||x==y)continue;root[x]=y;ei[s]=i;ej[s]=j;dg[i]++;dg[f+j]++;rec(k+1);dg[i]--;dg[f+j]--;root[x]=-1;}}
  void at(int k,int K,long c){if(k==K){rec(k);return;}int s=k&1?n-2-k/2:k/2;int a=max(0,s-g+1),b=min(f-1,s),w=b-a+1;int i=a+c%w,j=s-i,x=i,y=f+j;while(root[x]>=0)x=root[x];while(root[y]>=0)y=root[y];if(dg[i]>=DG||dg[f+j]>=DG||x==y)return;root[x]=y;ei[s]=i;ej[s]=j;dg[i]++;dg[f+j]++;at(k+1,K,c/w);dg[i]--;dg[f+j]--;root[x]=-1;}};
typedef vector<char> VC;
// sums (doubled, offset O) of weights w on distinct places of 0..f-1 not in mask M0
static void sums(const vector<int>&w,int f,u32 M0,int st,int O,VC&out){vector<VC> D(1u<<f);D[M0].assign(2*O+1,0);D[M0][O+st]=1;vector<u32> cur(1,M0),nx;for(int k:w){nx.clear();for(u32 M:cur){for(int i=0;i<f;i++)if(!(M>>i&1)){u32 N=M|1u<<i;if(D[N].empty()){D[N].assign(2*O+1,0);nx.push_back(N);}int x=k*(2*i-f+1);for(int s=max(0,-x);s<=2*O&&s+x<=2*O;s++)if(D[M][s])D[N][s+x]=1;}VC().swap(D[M]);}cur=nx;}
  out.assign(2*O+1,0);for(u32 M:cur)for(int s=0;s<=2*O;s++)out[s]|=D[M][s];}
static bool meet(const VC&a,const VC&b,int O){for(int s=0;s<=2*O;s++)if(a[s]&&b[2*O-s])return true;return false;}
int main(int c,char**v){int N0=atoi(v[1]),N1=atoi(v[2]);if(getenv("DEG"))DG=atoi(getenv("DEG"));bool NB=getenv("NOBAL")!=0;
  for(int n=1;n<=N1;n++){gen(n);if(n<N0)continue;
    for(int g=1;g<=n/2;g++){int f=n-g,K=min(n-1,8);long C=1;for(int k=0;k<K;k++){int s=k&1?n-2-k/2:k/2;C*=min(f-1,s)-max(0,s-g+1)+1;}
#pragma omp parallel for schedule(dynamic,1)
      for(long q=0;q<C;q++){W w;w.n=n;w.f=f;w.g=g;memset(w.root,-1,sizeof w.root);memset(w.dg,0,sizeof w.dg);w.at(0,K,q);}}
    vector<string> out(V[n].size());
#pragma omp parallel for schedule(dynamic,16)
    for(size_t x=0;x<V[n].size();x++){R&r=V[n][x];if(r.nm[1]=='*')continue;int k[24]={0},p[24],col[24],st[24],m=0,id=-1,q=-1,dist=0;for(char ch:r.nm)if(ch=='('){id++;p[id]=m?st[m-1]:-1;col[id]=m?1-col[p[id]]:0;if(m)k[p[id]]++;st[m++]=id;}else if(ch=='*'){q=id;dist=m-1;}else m--;
      int f=r.far,g=n-f,O=n*n,sq=col[q]?g:f;vector<int> w[2];for(int u=1;u<n;u++)if(u!=q&&k[u])w[col[u]].push_back(k[u]);int rb=k[0]-1,rq=k[q];
      if(!NB){if(col[q]){vector<VC> A(f),B(g);for(int t=0;t<f;t++)sums(w[0],f,1u<<t,rb*(2*t-f+1),O,A[t]);for(int s=0;s<g;s++)sums(w[1],g,1u<<s,rq*(2*s-g+1),O,B[s]);
          for(int t=0;t<f;t++)for(int s=0;s<g;s++)if(meet(A[t],B[s],O))r.B|=1ull<<(t*sq+s);}
      else{VC A,B;sums(w[1],g,0,0,O,B);for(int t=0;t<f;t++)for(int s=0;s<f;s++)if(s!=t){sums(w[0],f,1u<<t|1u<<s,rb*(2*t-f+1)+rq*(2*s-f+1),O,A);if(meet(A,B,O))r.B|=1ull<<(t*sq+s);}}}
      char z[200];snprintf(z,200,"%s %d %d %d %llx %llx",r.nm.c_str(),f,g,dist,(unsigned long long)r.J,(unsigned long long)r.B);out[x]=z;}
    for(auto&o:out)if(o.size())puts(o.c_str());}}
