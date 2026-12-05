// Balance game (README Lemma 10) over all trees at once.
// Cells 0..m (m=n-1); 0 and m start used, joined. With k cells unused, a move is
// (x unused, y used) with |x-y| = k  (equivalent to the balance rule; see REPORT.md).
// Usage: gamecount n
// Prints G(n) (# complete games), reachable states, dead-end states, prefix counts per layer.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u128;
string s128(u128 v){ if(!v) return "0"; string s; while(v){ s+=char('0'+int(v%10)); v/=10;} reverse(s.begin(),s.end()); return s; }
int main(int argc,char**argv){
  int n=atoi(argv[1]); int m=n-1; int I=m-1; // interior cells 1..m-1 -> bits 0..I-1
  size_t N=size_t(1)<<I; u128 FULL=N-1;
  vector<u128> f(N,0), r(N,0);
  auto used=[&](size_t S,int c)->bool{ if(c==0||c==m) return true; if(c<0||c>m) return false; return (S>>(c-1))&1; };
  // backward: f[S] = # completions
  f[N-1]=1;
  for(size_t S=N-1; S-->0;){
    int k=I-__builtin_popcountll(S); u128 t=0;
    for(int x=1;x<m;x++) if(!((S>>(x-1))&1)){ int mult=used(S,x+k)+used(S,x-k); if(mult) t+=u128(mult)*f[S|(size_t(1)<<(x-1))]; }
    f[S]=t;
  }
  // forward: r[S] = # move sequences reaching S
  r[0]=1;
  vector<u128> pref(I+1,0), deadpref(I+1,0), movesum(I+1,0); vector<long long> states(I+1,0), dead(I+1,0), live(I+1,0);
  long long maxmoves=0;
  for(size_t S=0;S<N;S++){ if(!r[S]) continue; int j=__builtin_popcountll(S); int k=I-j;
    states[j]++; pref[j]+=r[S]; if(f[S]) live[j]++;
    if(k==0) continue; long long mv=0;
    for(int x=1;x<m;x++) if(!((S>>(x-1))&1)){ int mult=used(S,x+k)+used(S,x-k); if(mult){ mv+=mult; r[S|(size_t(1)<<(x-1))]+=u128(mult)*r[S]; } }
    movesum[j]+=u128(mv)*r[S]; maxmoves=max(maxmoves,mv);
    if(mv==0){ dead[j]++; deadpref[j]+=r[S]; }
  }
  long long totdead=0; u128 totdeadpref=0; long long totstates=0;
  for(int j=0;j<=I;j++){ totdead+=dead[j]; totdeadpref+=deadpref[j]; totstates+=states[j]; }
  printf("n=%d G=%s reachable_states=%lld deadend_states=%lld deadend_prefixes=%s maxmoves=%lld\n",n,s128(f[0]).c_str(),totstates,totdead,s128(totdeadpref).c_str(),maxmoves);
  if(argc>2){ for(int j=0;j<=I;j++){ // per-layer: j moves made
      double avg = pref[j]? (double)movesum[j]/(double)pref[j]:0;
      printf("  j=%2d k=%2d states=%lld live=%lld dead=%lld prefixes=%s deadprefixes=%s avgmoves=%.4f\n",j,I-j,states[j],live[j],dead[j],s128(pref[j]).c_str(),s128(deadpref[j]).c_str(),avg);} }
}
