// Same as gamecount.cpp but only over reachable used-sets (layered, sparse). Usage: gamesparse n [v]
// Prints G(n), #reachable states, #dead-end states (reachable, not complete, no legal move),
// #reachable states from which the game can still be completed, dead-end prefixes,
// and with v: per-layer average number of legal moves along uniformly weighted prefixes.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u128; typedef unsigned long long u64;
string s128(u128 v){ if(!v) return "0"; string s; while(v){ s+=char('0'+int(v%10)); v/=10;} reverse(s.begin(),s.end()); return s; }
int n,m,I;
inline bool used(u64 S,int c){ if(c==0||c==m) return true; if(c<0||c>m) return false; return (S>>(c-1))&1; }
int main(int argc,char**argv){
  n=atoi(argv[1]); m=n-1; I=m-1; bool verbose=argc>2;
  vector<vector<u64>> L(I+1); vector<vector<u128>> R(I+1); vector<vector<double>> P(I+1); double pdead=0;
  L[0]={0}; R[0]={1}; P[0]={1.0};
  vector<u128> deadpref(I+1,0), movesum(I+1,0), pref(I+1,0); vector<long long> dead(I+1,0);
  for(int j=0;j<I;j++){ int k=I-j; unordered_map<u64,pair<u128,double>> nx; nx.reserve(L[j].size()*3);
    for(size_t i=0;i<L[j].size();i++){ u64 S=L[j][i]; u128 c=R[j][i]; double pr=P[j][i]; pref[j]+=c; long long mv=0;
      for(int x=1;x<m;x++) if(!((S>>(x-1))&1)) mv+=used(S,x+k)+used(S,x-k);
      if(!mv) pdead+=pr; long long tmv=mv; mv=0;
      for(int x=1;x<m;x++) if(!((S>>(x-1))&1)){ int mult=used(S,x+k)+used(S,x-k); if(mult){ mv+=mult; auto&e=nx[S|(1ULL<<(x-1))]; e.first+=u128(mult)*c; e.second+=pr*mult/tmv; } }
      movesum[j]+=u128(mv)*c; if(!mv){ dead[j]++; deadpref[j]+=c; if(getenv("SHOWDEAD")){ string r; for(int y=0;y<=m;y++) r+=used(S,y)?'#':'.'; printf("dead: %s  (k=%d unused)\n",r.c_str(),k);} } }
    vector<pair<u64,pair<u128,double>>> v(nx.begin(),nx.end()); sort(v.begin(),v.end(),[](auto&a,auto&b){return a.first<b.first;});
    for(auto&p:v){ L[j+1].push_back(p.first); R[j+1].push_back(p.second.first); P[j+1].push_back(p.second.second); }
  }
  pref[I]=R[I].empty()?0:R[I][0];
  // backward completions
  vector<vector<u128>> F(I+1); F[I].assign(L[I].size(),1);
  long long livecnt=L[I].size();
  for(int j=I-1;j>=0;j--){ int k=I-j; F[j].assign(L[j].size(),0);
    for(size_t i=0;i<L[j].size();i++){ u64 S=L[j][i]; u128 t=0;
      for(int x=1;x<m;x++) if(!((S>>(x-1))&1)){ int mult=used(S,x+k)+used(S,x-k); if(mult){ u64 T=S|(1ULL<<(x-1)); size_t p=lower_bound(L[j+1].begin(),L[j+1].end(),T)-L[j+1].begin(); t+=u128(mult)*F[j+1][p]; } }
      F[j][i]=t; if(t) livecnt++; } }
  long long tot=0, td=0; u128 tdp=0; for(int j=0;j<=I;j++){ tot+=L[j].size(); td+=dead[j]; tdp+=deadpref[j]; }
  printf("n=%d G=%s reachable_states=%lld live_states=%lld deadend_states=%lld deadend_prefixes=%s P(random_play_dead_end)=%.6g\n",n,s128(F[0][0]).c_str(),tot,livecnt,td,s128(tdp).c_str(),pdead);
  if(verbose) for(int j=0;j<I;j++) printf("  move %2d (k=%2d): states=%zu dead=%lld avg_legal_moves=%.4f P(dead here | prefix uniform)=%.3g\n",j+1,I-j,L[j].size(),dead[j],(double)movesum[j]/(double)pref[j],(double)deadpref[j]/(double)pref[j]);
  fflush(stdout);
}
