// sets.cpp N0 N1 [marks] : exact slot sets of all rooted branches on N0..N1 nodes, by running through every labelling with a gap.
// Rows 0..f-1, columns 0..g-1, one edge on each antidiagonal row+column = 0..n-2, no cycle.
// PC=k: a sixth column, the slots reached by a labelling glued from an outer and an inner piece, both on k or more nodes.
// Output: name far S balance join   DEG=D: only trees with all degrees <= D, the edge above the root counted. (masks over slots; balance = slots allowed by sum (deg-1)x = 0; join = slots the joining rule gives from exact smaller sets)
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
#include <unordered_map>
#include <omp.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32;
static inline u64 F(u64 x){x+=0x9e3779b97f4a7c15ull;x=(x^(x>>30))*0xbf58476d1ce4e5b9ull;x=(x^(x>>27))*0x94d049bb133111ebull;return x^(x>>31);}
struct R{string nm;int n,far;vector<int>ch;u64 sum,h;u32 S,bal,join,cut;};
int DG=99,PC=0; vector<R> T;vector<int> lo(1,0); unordered_map<u64,int> ix;
vector<u64> tk;vector<int> tv;u64 tm;
void gen(int n){ // all rooted trees on n nodes: multisets of smaller ones, indices non-increasing
  lo.resize(n+2);lo[n]=T.size();vector<R> out;vector<int> c;
  struct G{vector<int>&c;vector<R>&o;int n;void go(int rest,int mx){if(!rest){R r;r.n=n;r.ch=c;r.sum=0;int near=0;r.nm="(";for(int i:c){r.nm+=T[i].nm;r.sum+=T[i].h;near+=T[i].far;}r.nm+=")";r.far=n-near;r.h=F(r.sum);r.S=r.bal=r.join=r.cut=0;o.push_back(r);return;}
    if((int)c.size()>=DG-1)return;for(int i=min(mx,lo[rest+1]-1);i>=0;i--){c.push_back(i);go(rest-T[i].n,i);c.pop_back();}}} g{c,out,n};
  lo[n+1]=lo[n];if(n==1)g.go(0,0);else g.go(n-1,lo[n]-1);
  for(auto&r:out){ix[r.h]=T.size();T.push_back(r);}lo[n+1]=T.size();}
void table(int n){size_t k=lo[n+1]-lo[n];u64 z=1;while(z<4*k)z<<=1;tm=z-1;tk.assign(z,0);tv.assign(z,-1);for(int i=lo[n];i<lo[n+1];i++){u64 p=T[i].h&tm;while(tv[p]>=0)p=(p+1)&tm;tk[p]=T[i].h;tv[p]=i;}}
struct W{int n,f,g;int dg[24];int ei[24],ej[24];int root[24];vector<u32>*S,*S2;
  bool cuts(){int R[24],C[24];int r=n,c=n;for(int s=n-2;s>0;s--){r=min(r,ei[s]);c=min(c,ej[s]);R[s]=r;C[s]=c;}r=c=0;
    for(int a=2;a<=n-PC;a++){r=max(r,ei[a-2]+1);c=max(c,ej[a-2]+1);if(a>=PC&&r+c==a&&R[a]==r&&C[a]==c)return true;}return false;}   // sums 0..a-2 and a..n-2 lie in two boxes: glued from an outer piece on a nodes and an inner one
  void done(){bool ct=PC&&cuts();int d[24]={0},a[24][24];for(int s=0;s<n-1;s++){int x=ei[s],y=f+ej[s];a[x][d[x]++]=y;a[y][d[y]++]=x;}
    int q[24],p[24];u64 s[24];q[0]=0;p[0]=-1;int m=1;for(int i=0;i<m;i++){int u=q[i];s[u]=0;for(int k=0;k<d[u];k++){int w=a[u][k];if(w!=p[u]){p[w]=u;q[m++]=w;}}}
    u64 dn[24];for(int i=n-1;i>0;i--){int u=q[i];dn[u]=F(s[u]);s[p[u]]+=dn[u];}
    for(int i=0;i<n;i++){int u=q[i];if(i)s[u]+=F(s[p[u]]-dn[u]);if(d[u]>=DG)continue;u64 h=F(s[u]);u64 z=h&tm;while(tk[z]!=h)z=(z+1)&tm;u32&r=(*S)[tv[z]-lo[n]];u32 b=1u<<(u<f?u:u-f);if(!(r&b))
#pragma omp atomic
      r|=b;
      if(ct){u32&r2=(*S2)[tv[z]-lo[n]];if(!(r2&b))
#pragma omp atomic
        r2|=b;}}}
  void rec(int k){if(k==n-1){done();return;}int s=k&1?n-2-k/2:k/2;for(int i=max(0,s-g+1);i<=min(f-1,s);i++){int j=s-i,x=i,y=f+j;while(root[x]>=0)x=root[x];while(root[y]>=0)y=root[y];if(dg[i]>=DG||dg[f+j]>=DG||x==y)continue;root[x]=y;ei[s]=i;ej[s]=j;dg[i]++;dg[f+j]++;rec(k+1);dg[i]--;dg[f+j]--;root[x]=-1;}}
  // split: first K levels by counter
  bool at(int k,int K,long c){if(k==K){rec(k);return true;}int s=k&1?n-2-k/2:k/2;int a=max(0,s-g+1),b=min(f-1,s),w=b-a+1;int i=a+c%w,j=s-i,x=i,y=f+j;while(root[x]>=0)x=root[x];while(root[y]>=0)y=root[y];if(dg[i]>=DG||dg[f+j]>=DG||x==y)return false;root[x]=y;ei[s]=i;ej[s]=j;dg[i]++;dg[f+j]++;at(k+1,K,c/w);dg[i]--;dg[f+j]--;root[x]=-1;return true;}};
void sums(vector<int> w,int f,vector<vector<char>>&A,int off,int rt){ // A[t][sum+off]: doubled sums; rt = weight of root (placed at t) or -1
  sort(w.begin(),w.end());int m=w.size();vector<vector<vector<char>>> dummy;
  int T0=rt<0?1:f;A.assign(T0,vector<char>(2*off+1,0));
  for(int t=0;t<T0;t++){vector<vector<char>> D(1<<f);u32 st=rt<0?0:1u<<t;D[st].assign(2*off+1,0);D[st][off+(rt<0?0:rt*(2*t-f+1))]=1;
    vector<u32> cur(1,st);for(int k=0;k<m;k++){vector<u32> nx;for(u32 M:cur){int from=0;if(0)from=0;for(int i=from;i<f;i++)if(!(M>>i&1)){u32 N=M|1u<<i;if(D[N].empty()){D[N].assign(2*off+1,0);nx.push_back(N);}int d=w[k]*(2*i-f+1);for(int s=0;s<=2*off;s++)if(D[M][s]&&s+d>=0&&s+d<=2*off)D[N][s+d]=1;}vector<char>().swap(D[M]);}cur=nx;}
    for(u32 M:cur)for(int s=0;s<=2*off;s++)A[t][s]|=D[M][s];}}
void deg(int i,int c,vector<int>*w,bool root){if(!root&&T[i].ch.size())w[c].push_back(T[i].ch.size());for(int k:T[i].ch)deg(k,1-c,w,false);}
int main(int c,char**v){int N0=atoi(v[1]),N1=atoi(v[2]);bool bal=getenv("BAL")!=0;if(getenv("PC"))PC=atoi(getenv("PC"));if(getenv("DEG"))DG=atoi(getenv("DEG"));for(int n=1;n<=N1;n++){gen(n);
    if(n==1){T[0].S=1;}else{table(n);vector<u32> S(lo[n+1]-lo[n],0),S2=S;
      for(int g=1;g<=n/2;g++){int f=n-g;int K=min(n-1,DG<9?12:8);long C=1;for(int k=0;k<K;k++){int s=k&1?n-2-k/2:k/2;C*=min(f-1,s)-max(0,s-g+1)+1;}
#pragma omp parallel for schedule(dynamic,1)
        for(long q=0;q<C;q++){W w;w.n=n;w.f=f;w.g=g;w.S=&S;w.S2=&S2;memset(w.root,-1,sizeof w.root);memset(w.dg,0,sizeof w.dg);w.at(0,K,q);}}
      for(size_t i=0;i<S.size();i++)T[lo[n]+i].S=S[i],T[lo[n]+i].cut=S2[i];}
    #pragma omp parallel for schedule(dynamic,64)
    for(int i=lo[n];i<lo[n+1];i++){R&r=T[i];if(n>1){for(size_t k=0;k<r.ch.size();k++){if(k&&r.ch[k]==r.ch[k-1])continue;R&C=T[r.ch[k]];R&X=T[ix[F(r.sum-C.h)]];u32 d=C.S&X.S;for(int t=0;t<20;t++)if(d>>t&1)r.join|=1u<<(X.far-1-t)|1u<<(C.n-C.far+t);}}else r.join=1;
      if(bal&&n>=N0){vector<int> w[2];deg(i,0,w,true);int g=n-r.far,off=n*n;vector<vector<char>>A,B;sums(w[0],r.far,A,off,(int)r.ch.size()-1);if(g)sums(w[1],g,B,off,-1);else B.assign(1,vector<char>(2*off+1,0)),B[0][off]=1;
        for(int t=0;t<r.far;t++)for(int s=0;s<=2*off;s++)if(A[t][s]&&B[0][2*off-s]){r.bal|=1u<<t;break;}}}
    if(n>=N0)for(int i=lo[n];i<lo[n+1];i++){printf("%s %d %u %u %u",T[i].nm.c_str(),T[i].far,T[i].S,T[i].bal,T[i].join);if(PC)printf(" %u",T[i].cut);puts("");};fflush(stdout);
    long full=0,none=0,mid=0,je=0;for(int i=lo[n];i<lo[n+1];i++){u32 a=(1u<<T[i].far)-1;full+=T[i].S==a;none+=!T[i].S;mid+=(T[i].far&1)&&T[i].S==(a^(1u<<T[i].far/2));je+=T[i].S==T[i].join;}
    fprintf(stderr,"n %d rooted %d full %ld none %ld only-middle-missing %ld join exact %ld\n",n,lo[n+1]-lo[n],full,none,mid,je);}}
