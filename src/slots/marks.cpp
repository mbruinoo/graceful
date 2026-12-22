// marks.cpp N0 N1 : slot sets with a mark, exact, by running through every labelling with a gap. DEG=D: all degrees <= D, edge above the root counted.
// Output lines:  A name far M S   : * is a leaf y; M = slots of the root in labellings where y comes off alone (y out, line closed up: still graceful)
//                B name far R S   : * is a node p, not the root; R = slots of the root in labellings of this branch that are ready at p, gap kept (a new leaf on p goes in and comes off alone)
//                                    S = plain slot set of the same branch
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
struct R{string nm;int far;u64 sum,h;u32 S,A,B;bool leaf;int base;}; int DG=99;
struct Tab{vector<u64>k;vector<int>v;u64 m;void make(vector<R>&T){u64 z=16;while(z<4*T.size())z<<=1;m=z-1;k.assign(z,0);v.assign(z,-1);for(size_t i=0;i<T.size();i++){u64 p=T[i].h&m;while(v[p]>=0)p=(p+1)&m;k[p]=T[i].h;v[p]=i;}}
  int get(u64 h){u64 p=h&m;while(k[p]!=h){if(v[p]<0){return -1;}p=(p+1)&m;}return v[p];}};
vector<R> U[24],V[24];Tab TU[24],TV[24]; // unmarked, marked
struct Ref{int n,i;};
void gen(int n){vector<Ref> c;struct G{vector<Ref>&c;int n;void out(int far0,const R*mk,bool self){R r;r.sum=self?MK:0;r.nm=self?"(*":"(";int near=0;if(mk){r.nm+=mk->nm;r.sum+=mk->h;near+=mk->far;}for(auto&x:c){R&t=U[x.n][x.i];r.nm+=t.nm;r.sum+=t.h;near+=t.far;}r.nm+=")";r.far=n-near;r.h=F(r.sum);r.S=r.A=r.B=0;r.leaf=self?c.empty():mk?mk->leaf:false;
      u64 q=0;(void)q;r.base=-1;(self||mk?V[n]:U[n]).push_back(r);}
    void go(int rest,int mn,int mi,const R*mk,bool self,int cap){if(!rest){out(0,mk,self);return;}if((int)c.size()>=cap)return;for(int k=min(mn,rest);k>=1;k--)for(int i=(k==mn?mi:(int)U[k].size()-1);i>=0;i--){c.push_back({k,i});go(rest-k,k,i,mk,self,cap);c.pop_back();}}}g{c,n};
  int cap=DG-1;g.go(n-1,n-1,n>1?(int)U[n-1].size()-1:0,0,false,cap);g.go(n-1,n-1,n>1?(int)U[n-1].size()-1:0,0,true,cap);
  for(int k=1;k<n;k++)for(size_t i=0;i<V[k].size();i++){R mk=V[k][i];int rest=n-1-k;g.go(rest,max(rest,1),rest>0?(int)U[rest].size()-1:0,&mk,false,cap-1);}
  TU[n].make(U[n]);TV[n].make(V[n]);}
static inline void orr(u32&r,u32 b){if(!(r&b)){
#pragma omp atomic
  r|=b;}}
struct W{int n,f,g;int dg[24];int ei[24],ej[24];int root[24];
  void hashes(int N,int st,int d[],int a[][24],int skip,int mark,u64*h){ // hash of the tree (without node skip) from every root
    int q[24],p[24];u64 s[24],dn[24];q[0]=st;p[st]=-1;int m=1;for(int i=0;i<m;i++){int u=q[i];s[u]=u==mark?MK:0;for(int k=0;k<d[u];k++){int w=a[u][k];if(w!=p[u]&&w!=skip){p[w]=u;q[m++]=w;}}}
    for(int i=m-1;i>0;i--){int u=q[i];dn[u]=F(s[u]);s[p[u]]+=dn[u];}for(int i=0;i<m;i++){int u=q[i];if(i)s[u]+=F(s[p[u]]-dn[u]);h[u]=F(s[u]);}}
  void done(){int d[24]={0},a[24][24];for(int s=0;s<n-1;s++){int x=ei[s],y=f+ej[s];a[x][d[x]++]=y;a[y][d[y]++]=x;}
    u64 h[24];hashes(n,0,d,a,-1,-1,h);for(int u=0;u<n;u++)if(d[u]<DG){int i=TU[n].get(h[u]);orr(U[n][i].S,1u<<(u<f?u:u-f));}
    if(n<3)return;
    for(int y=0;y<n;y++)if(d[y]==1){int s0=0;for(int s=0;s<n-1;s++)if(ei[s]==y||f+ej[s]==y)s0=s;bool ok=true;int z=y<f?y:y-f;
      for(int s=0;s<n-1&&ok;s++)if(s!=s0){int c=y<f?ei[s]:ej[s];ok=(s>s0)==(c>z);}if(!ok)continue;int p=a[y][0];
      hashes(n,0,d,a,-1,y,h);for(int u=0;u<n;u++)if(u!=y&&d[u]<DG){int i=TV[n].get(h[u]);orr(V[n][i].A,1u<<(u<f?u:u-f));}
      hashes(n,y==0?1:0,d,a,y,p,h);
      for(int u=0;u<n;u++)if(u!=y&&u!=p&&d[u]<DG){int t=u<f?u:u-f;if((u<f)==(y<f)&&t>z)t--;int i=TV[n-1].get(h[u]);orr(V[n-1][i].B,1u<<t);}}}
  void rec(int k){if(k==n-1){done();return;}int s=k&1?n-2-k/2:k/2;for(int i=max(0,s-g+1);i<=min(f-1,s);i++){int j=s-i,x=i,y=f+j;while(root[x]>=0)x=root[x];while(root[y]>=0)y=root[y];if(dg[i]>=DG||dg[f+j]>=DG||x==y)continue;root[x]=y;ei[s]=i;ej[s]=j;dg[i]++;dg[f+j]++;rec(k+1);dg[i]--;dg[f+j]--;root[x]=-1;}}
  void at(int k,int K,long c){if(k==K){rec(k);return;}int s=k&1?n-2-k/2:k/2;int a=max(0,s-g+1),b=min(f-1,s),w=b-a+1;int i=a+c%w,j=s-i,x=i,y=f+j;while(root[x]>=0)x=root[x];while(root[y]>=0)y=root[y];if(dg[i]>=DG||dg[f+j]>=DG||x==y)return;root[x]=y;ei[s]=i;ej[s]=j;dg[i]++;dg[f+j]++;at(k+1,K,c/w);dg[i]--;dg[f+j]--;root[x]=-1;}};
int main(int c,char**v){int N0=atoi(v[1]),N1=atoi(v[2]);if(getenv("DEG"))DG=atoi(getenv("DEG"));
  for(int n=1;n<=N1;n++){gen(n);if(n==1){U[1][0].S=1;continue;}
    for(int g=1;g<=n/2;g++){int f=n-g,K=min(n-1,8);long C=1;for(int k=0;k<K;k++){int s=k&1?n-2-k/2:k/2;C*=min(f-1,s)-max(0,s-g+1)+1;}
#pragma omp parallel for schedule(dynamic,1)
      for(long q=0;q<C;q++){W w;w.n=n;w.f=f;w.g=g;memset(w.root,-1,sizeof w.root);memset(w.dg,0,sizeof w.dg);w.at(0,K,q);}}}
  for(int n=N0;n<=N1;n++)for(auto&r:V[n]){if(r.nm[1]=='*')continue;string s;for(char ch:r.nm)if(ch!='*')s+=ch;
    // plain hash from the name
    vector<u64> st;for(char ch:s)if(ch=='(')st.push_back(0);else{u64 h=F(st.back());st.pop_back();if(st.empty())st.push_back(h);else st.back()+=h;}
    u32 S=U[n][TU[n].get(st[0])].S;if(r.leaf)printf("A %s %d %u %u\n",r.nm.c_str(),r.far,r.A,S);if(n<N1)printf("B %s %d %u %u\n",r.nm.c_str(),r.far,r.B,S);}}
