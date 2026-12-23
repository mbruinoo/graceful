// Item 1. All pairs (S, L), (T, L') of gracefully labelled trees on the same n nodes. Name the nodes by their number in L, so L = identity
// and S is a set of slots; T is any gracefully labelled tree U carried back by any permutation pi (L' = pi). Every pair occurs this way, once.
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int main(int c, char**v){ int N = atoi(v[1]);
 for (int n = 2; n <= N; n++) {
  vector<array<int,8>> G; array<int,8> e{};                    // e[k] = low end of the edge of length k
  function<void(int)> go = [&](int k){ if (k == n) { vector<int> p(n); iota(p.begin(), p.end(), 0); function<int(int)> f = [&](int x){ return p[x]==x?x:f(p[x]); };
     for (int j = 1; j < n; j++) { int a = f(e[j]), b = f(e[j]+j); if (a==b) return; p[a]=b; } G.push_back(e); return; }
     for (int i = 0; i + k < n; i++) { e[k] = i; go(k+1); } }; go(1);
  ll pairs=0, bad=0, moves=0, odd=0, oddLeafP=0, oddInner=0, evenLeaves=0, oddNoEvenParity=0;
  vector<int> pi(n), inv(n); iota(pi.begin(), pi.end(), 0);
  do { for (int i=0;i<n;i++) inv[pi[i]]=i;
   for (auto&U:G) { int dT[8]={0}; bool A[8][8]={}; for (int k=1;k<n;k++){int a=inv[U[k]],b=inv[U[k]+k]; dT[a]++;dT[b]++;A[a][b]=A[b][a]=1;}
    int cnt=0; for (int y=0;y<n;y++) if (dT[y]%2==0 && (pi[y]-y)%2) cnt++;
    for (auto&S:G) { int dS[8]={0}; int miss=0,mk=0; for (int k=1;k<n;k++){dS[S[k]]++;dS[S[k]+k]++; if(!A[S[k]][S[k]+k]) miss++,mk=k;}
     int w=0; for (int y=0;y<n;y++) w+=(dT[y]-dS[y])*y; pairs++; if ((w-cnt)%2) bad++;
     if (miss==1) for (int o=0;o<2;o++) { int x=o?S[mk]:S[mk]+mk, q=o?S[mk]+mk:S[mk]; if (dS[x]!=1||dT[x]!=1) continue;   // leaf x moved from q to p
       int p=-1; for(int y=0;y<n;y++) if(A[x][y]) p=y; if (p==q) continue; moves++;
       bool leaves=true; for(int y=0;y<n;y++) if (pi[y]!=y&&dS[y]!=1) leaves=false;
       if ((p-q)%2) { odd++; if (cnt%2==0) oddNoEvenParity++; if (leaves) (dS[p]==1?oddLeafP:oddInner)++; } else if (leaves) evenLeaves++; } } }
  } while (next_permutation(pi.begin(),pi.end()));
  printf("n=%d: graceful slot trees %zu, pairs %lld, count rule broken %lld; leaf moves %lld, odd %lld (without a parity change at an even node %lld); by leaves of S alone: odd with p a leaf %lld, odd with p not a leaf %lld, even %lld\n",n,G.size(),pairs,bad,moves,odd,oddNoEvenParity,oddLeafP,oddInner,evenLeaves); fflush(stdout);
 } }
