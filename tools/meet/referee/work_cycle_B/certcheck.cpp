// Exact integer check. File: k v0 N / h(1..N) / g(0..N). Verifies g>=0 and that every closed walk x1->..->xj, j<=k, with far ends
// q_i = x_i +- x_{i+1} in 0..N has sum h(x_i)+g(q_i) >= 0, and that h(1)+..+h(N) + v0*g(0) + g(1)+..+g(N) < 0.
// Then no line on slots 0..N with v on slot 0 of degree v0 and at most one child per other node has all cycles of length <= k.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; int main(int c,char**v){for(int f=1;f<c;f++){ifstream i(v[f]);int k,r,N;i>>k>>r>>N;vector<ll>h(N+1),g(N+1);for(int x=1;x<=N;x++)i>>h[x];for(auto&x:g)i>>x;if(!i){puts("short file");return 1;}
 const ll I=1ll<<50;vector<vector<ll>>W(N+1,vector<ll>(N+1,I)),D;bool ok=true;ll tot=(r-1)*g[0];for(ll x:g){tot+=x;ok&=x>=0;}for(int x=1;x<=N;x++){tot+=h[x];for(int y=1;y<=N;y++){if(x+y<=N)W[x][y]=h[x]+g[x+y];if(x>=y)W[x][y]=min(W[x][y],h[x]+g[x-y]);}}
 D=W;ll mn=I;for(int j=1;j<=k;j++){if(j>1){auto M=vector<vector<ll>>(N+1,vector<ll>(N+1,I));for(int x=1;x<=N;x++)for(int z=1;z<=N;z++)for(int y=1;y<=N;y++)M[x][y]=min(M[x][y],D[x][z]+W[z][y]);D=M;}for(int x=1;x<=N;x++)mn=min(mn,D[x][x]);}
 printf("k %d, deg v %d, nodes %d: least closed walk %lld, total %lld -> %s\n",k,r,N+1,mn,tot,ok&&mn>=0&&tot<0?"CERTIFIED: no line with all cycles <= k":"not a certificate");}}
