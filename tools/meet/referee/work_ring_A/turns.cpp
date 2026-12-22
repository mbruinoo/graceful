// Referee ring_A. usage: turns t m j [form]   Every core X of m nodes and depth t (graceful path on 0..m-1, first node on t): does a tower of tip leaves
// at gaps > t and j-steps inside the core lead from X to form 0: ring of 2t+1 nodes + X mirrored; form 1: ring of 2t+2 nodes + X?
// Exhaustive (every core of every size on the way, at most 17 nodes). Prints the least number of j-steps over all X, or NO; then the same
// for cycles that pass through several shapes of X before they close.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> W; typedef unsigned __int128 U;
void gen(int n,W&w,int us,int ul,vector<W>&o){ if((int)w.size()==n){o.push_back(w);return;}
  for(int y=0;y<n;y++){ if(us>>y&1)continue; int l=abs(y-w.back()); if(ul>>l&1)continue; w.push_back(y);gen(n,w,us|1<<y,ul|1<<l,o);w.pop_back(); } }
U key(const W&w){U k=0;for(size_t i=1;i<w.size();i++)k|=(U)min(w[i],w[i-1])<<4*(abs(w[i]-w[i-1])-1);return k;}
int main(int c,char**v){int t=atoi(v[1]),m=atoi(v[2]),J=atoi(v[3]),f=c>4?atoi(v[4]):0,K=2*t+1+f; assert(m+K<=17&&m>t);
  vector<vector<W>> L(K+1); vector<vector<vector<int>>> A(K+1); vector<map<W,int>> id(K+1);
  for(int k=0;k<=K;k++){int n=m+k;W w{t};gen(n,w,1<<t,0,L[k]);int N=L[k].size();A[k].resize(N);vector<U> q(N);for(int i=0;i<N;i++){id[k][L[k][i]]=i;q[i]=key(L[k][i]);}
    for(int M=1;M<1<<(n-1);M++)if(__builtin_popcount(M)==min(J,n-1)){U z=0;for(int l=0;l<n-1;l++)if(M>>l&1)z|=(U)15<<4*l;vector<pair<U,int>> s(N);for(int i=0;i<N;i++)s[i]={q[i]&~z,i};sort(s.begin(),s.end());
      for(int i=0,j;i<N;i=j){for(j=i;j<N&&s[j].first==s[i].first;j++);for(int a=i;a<j;a++)for(int b=i;b<j;b++)if(a!=b)A[k][s[a].second].push_back(s[b].second);}}
    for(auto&x:A[k]){sort(x.begin(),x.end());x.erase(unique(x.begin(),x.end()),x.end());}}
  int best=1e9;W bx;int yes=0;int n0=L[0].size();vector<vector<int>> D(n0,vector<int>(n0,INT_MAX));
  auto ringof=[&](const W&X){int M=m+K-1;W r;for(int i=0;i<=t;i++){r.push_back(t-i);if(f)r.push_back(M-t+i);else if(i<t)r.push_back(M-t+1+i);}for(int z:X)r.push_back(f?t+1+z:M-t-z);return r;};
  for(size_t x=0;x<L[0].size();x++){const W&X=L[0][x];W r=ringof(X);
    int goal=id[K].at(r);                     // .at throws if ring + X were not a core (Lemma 2)
    vector<int> d(L[0].size(),INT_MAX);d[x]=0;
    for(int k=0;;k++){priority_queue<pair<int,int>,vector<pair<int,int>>,greater<>> Q;for(size_t i=0;i<d.size();i++)if(d[i]<INT_MAX)Q.push({d[i],i});
      while(Q.size()){auto[e,i]=Q.top();Q.pop();if(e>d[i])continue;for(int j:A[k][i])if(e+1<d[j]){d[j]=e+1;Q.push({e+1,j});}}
      if(k==K)break; vector<int> g(L[k+1].size(),INT_MAX);
      for(size_t i=0;i<d.size();i++)if(d[i]<INT_MAX)for(int h=t+1;h<=m+k;h++){W y=L[k][i];for(int&z:y)z+=z>=h;y.push_back(h);auto it=id[k+1].find(y);if(it!=id[k+1].end())g[it->second]=min(g[it->second],d[i]);}
      d=g;}
    for(int y=0;y<n0;y++)D[x][y]=d[id[K].at(ringof(L[0][y]))];
    if(d[goal]<INT_MAX){yes++;if(d[goal]<best){best=d[goal];bx=X;}}}
  printf("t=%d m=%d j=%d ring %d: cores X %zu, with a turn %d",t,m,J,K,L[0].size(),yes);if(yes){printf(", fewest steps %d, X =",best);for(int z:bx)printf(" %d",z);}else printf(", NO");
  // cycles X -> ring + Y -> ring + ring + Z .. -> X again: least steps per leaf (Karp)
  vector<vector<double>> F(n0+1,vector<double>(n0,1e18));for(int i=0;i<n0;i++)F[0][i]=0;
  for(int k=1;k<=n0;k++)for(int i=0;i<n0;i++)for(int j=0;j<n0;j++)if(D[i][j]<INT_MAX&&F[k-1][i]<1e17)F[k][j]=min(F[k][j],F[k-1][i]+D[i][j]);
  double mu=1e18;for(int j=0;j<n0;j++)if(F[n0][j]<1e17){double w=-1e18;for(int k=0;k<n0;k++)if(F[k][j]<1e17)w=max(w,(F[n0][j]-F[k][j])/(n0-k));mu=min(mu,w);}
  if(mu<1e17)printf("; over several rings %.4f steps per leaf",mu/K);else printf("; no cycle through several shapes either");puts("");}
