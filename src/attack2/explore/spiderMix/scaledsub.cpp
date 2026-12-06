// SCALED SUB-DEALS.  Enumerate every valid deal of every spider with M edges (NOLEAF=1: no leg of length 1)
// and look for a set Z of legs whose labels and whose numbers are both exactly {k, 2k, ..., n'k} (k >= 2, n' >= 2).
// Such Z can be replaced by k * (any valid deal on n' edges): the "residue swap".
// Prints counts per (k, n') and a few examples (deals whose Z is not all leaves).   Usage: scaledsub M
#include <bits/stdc++.h>
using namespace std;
int M,K; int L[64],cnt_[64],cur[64]; bool used[256]; vector<int> lab[64], num[64];
map<pair<int,int>,long long> hits; long long ndeals=0, withany=0; int shown=0;
void test(){ ndeals++; bool any=false;
  for(int k=2;k<=M/2;k++){
    // legs entirely in kZ
    vector<int> Zs; for(int i=0;i<K;i++){ bool ok=true; for(size_t j=0;j<lab[i].size();j++) if(lab[i][j]%k||num[i][j]%k){ok=false;break;} if(ok) Zs.push_back(i); }
    if(Zs.empty()) continue;
    // try subsets of Zs (small) whose label set = number set = k*[1..n']
    int z=Zs.size(); if(z>16) z=16;
    for(int mask=1; mask<(1<<z); mask++){ vector<int> ls, ns; bool nonleaf=false;
      for(int b=0;b<z;b++) if(mask>>b&1){ int i=Zs[b]; for(int x:lab[i]) ls.push_back(x/k); for(int w:num[i]) ns.push_back(w/k); if(lab[i].size()>1) nonleaf=true; }
      int np=ls.size(); if(np<2) continue; sort(ls.begin(),ls.end()); sort(ns.begin(),ns.end()); bool ok=true;
      for(int t=0;t<np;t++) if(ls[t]!=t+1||ns[t]!=t+1){ok=false;break;}
      if(!ok) continue; hits[{k,np}]++; any=true;
      if(nonleaf && shown<12){ shown++; printf("k=%d n'=%d Z=",k,np); for(int b=0;b<z;b++) if(mask>>b&1){ int i=Zs[b]; printf("["); for(size_t j=0;j<num[i].size();j++) printf("%s%+d",j?" ":"",(lab[i][j]>(j?lab[i][j-1]:0)?1:-1)*num[i][j]); printf("]"); }
        printf("   deal:"); for(int i=0;i<K;i++){ printf(" ["); for(size_t j=0;j<num[i].size();j++) printf("%s%+d",j?" ":"",(lab[i][j]>(j?lab[i][j-1]:0)?1:-1)*num[i][j]); printf("]"); } printf("\n"); }
    } }
  if(any) withany++; }
void rec(int t){ if(t==0){ test(); return; }
  for(int i=0;i<K;i++){ if(cnt_[i]==L[i]) continue; if(cnt_[i]==0 && i>0 && L[i-1]==L[i] && cnt_[i-1]==0) continue;
    for(int sg=0;sg<(cnt_[i]>0?2:1);sg++){ int x=(cnt_[i]==0||sg==1)?cur[i]+t:cur[i]-t; if(x<1||x>M||used[x]) continue;
      int old=cur[i]; cur[i]=x; used[x]=1; cnt_[i]++; lab[i].push_back(x); num[i].push_back(t); rec(t-1); lab[i].pop_back(); num[i].pop_back(); cnt_[i]--; used[x]=0; cur[i]=old; } } }
vector<int> part;
void gen(int rem,int mx){ if(rem==0){ if(getenv("NOLEAF")) for(int x:part) if(x==1) return; if(part.size()<3) return; K=part.size(); for(int i=0;i<K;i++){L[i]=part[i];cnt_[i]=0;cur[i]=0;lab[i].clear();num[i].clear();} memset(used,0,sizeof used); rec(M); return; }
  for(int x=min(rem,mx);x>=1;x--){ part.push_back(x); gen(rem-x,x); part.pop_back(); } }
int main(int argc,char**argv){ M=atoi(argv[1]); gen(M,M); printf("M=%d deals(>=3 legs)=%lld with a scaled sub-deal=%lld\n",M,ndeals,withany); for(auto&h:hits) printf("  k=%d n'=%d: %lld\n",h.first.first,h.first.second,h.second); }
