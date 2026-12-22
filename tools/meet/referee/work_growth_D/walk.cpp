// Referee D, own code.  least(k,N,a,b,mode): the largest value of a closed walk x1->x2->..->xj->x1 (j<=k) on slots 1..N, where a step
// x->y costs a[x]+max b[p] over far ends p allowed for a bracket of slot x with length y.  mode 0: p=x-y or x+y in 0..N.
// mode 1 (blocks): p in {x+y-1,x+y,x-y,x-y+1} in 1..N.  64-bit whole numbers.  walks(): float version, returns improving simple cycles.
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cstring>
#include <thread>
using namespace std; typedef int64_t ll;
extern "C" ll largest(int k,int N,const ll*a,const ll*b,int mode,int*len){
  const ll M=-(1LL<<60); vector<ll>W((size_t)N*N,M);
  for(int x=1;x<=N;x++)for(int y=1;y<=N;y++){ll m=M;auto t=[&](int p){if(p>=(mode?1:0)&&p<=N)m=max(m,b[p]);};
    if(mode){t(x+y-1);t(x+y);t(x-y);t(x-y+1);}else{t(x+y);if(x>=y)t(x-y);} if(m>M)W[(size_t)(x-1)*N+y-1]=a[x-1]+m;}
  ll best=M;*len=0; int T=max(1u,thread::hardware_concurrency()); vector<ll>bt(T,M);vector<int>bl(T,0);vector<thread>th;
  for(int t=0;t<T;t++)th.emplace_back([&,t]{vector<ll>d(N),e(N);for(int s=t;s<N;s+=T){for(int y=0;y<N;y++)d[y]=W[(size_t)s*N+y];
    for(int j=1;;j++){if(d[s]>bt[t]){bt[t]=d[s];bl[t]=j;} if(j==k)break; fill(e.begin(),e.end(),2*M);
      for(int m=0;m<N;m++){ll q=d[m];if(q<=M/2)continue;const ll*w=&W[(size_t)m*N];for(int y=0;y<N;y++){ll v=q+w[y];if(v>e[y])e[y]=v;}} swap(d,e);}}});
  for(auto&t:th)t.join(); for(int t=0;t<T;t++)if(bt[t]>best){best=bt[t];*len=bl[t];} return best;}
// float pricing: for each start s and length j the best closed walk; writes rows k*2 ints (slot, far end) padded with 0,-1; returns count
extern "C" int walks(int k,int N,const double*a,const double*b,double tol,int*out,int cap){
  vector<double>W((size_t)N*N,-1e18);vector<int>P((size_t)N*N,-1);
  for(int x=1;x<=N;x++)for(int y=1;y<=N;y++){double m=-1e18;int q=-1;if(x>=y){m=b[x-y];q=x-y;}if(x+y<=N&&b[x+y]>m){m=b[x+y];q=x+y;}if(q>=0){W[(size_t)(x-1)*N+y-1]=a[x-1]+m;P[(size_t)(x-1)*N+y-1]=q;}}
  int n=0; vector<vector<double>>D(k+1,vector<double>(N));vector<vector<int>>R(k+1,vector<int>(N));
  for(int s=0;s<N;s++){for(int y=0;y<N;y++){D[1][y]=W[(size_t)s*N+y];R[1][y]=s;}
    for(int j=1;j<=k;j++){ if(j>1){fill(D[j].begin(),D[j].end(),-1e18);for(int m=0;m<N;m++){double q=D[j-1][m];if(q<-1e17)continue;for(int y=0;y<N;y++){double v=q+W[(size_t)m*N+y];if(v>D[j][y]){D[j][y]=v;R[j][y]=m;}}}}
      if(D[j][s]>tol&&n<cap){vector<int>z;int y=s;for(int i=j;i>=1;i--){y=R[i][y];z.push_back(y);}reverse(z.begin(),z.end());
        vector<int>u=z;sort(u.begin(),u.end());if(unique(u.begin(),u.end())!=u.end()||z[0]!=u[0])continue; // simple, named from its smallest slot
        int*o=out+(size_t)n*2*k;for(int i=0;i<k;i++){o[2*i]=0;o[2*i+1]=-1;}
        for(int i=0;i<j;i++){o[2*i]=z[i]+1;o[2*i+1]=P[(size_t)z[i]*N+z[(i+1)%j]];}n++;}}}
  return n;}
