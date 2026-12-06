// WINDOW SCAN.  Enumerate every valid deal of every spider with M edges (all leg multisets, any number of legs),
// and test whether it is a WINDOW GLUING with parameters (m, k, n), M = m + k n, k >= 2, n >= 2:
//   - some set of legs (the bottom S) uses exactly the labels 1..m and the numbers 1..m;
//   - every other label x > m projects to ceil((x-m)/k) in 1..n, every other number w likewise, and along
//     every top leg  |proj(x_j) - proj(x_{j-1})| = proj(w_j)  (projection of the centre is 0), with the same direction;
//   - the top legs split into k groups, each group projecting to a valid deal on n edges (labels 1..n once,
//     numbers 1..n once; strictly decreasing numbers along legs).
// Prints, per (M, m, k), the number of deals that are window gluings, flagging k != 2m+1.
// Usage: winscan M
#include <bits/stdc++.h>
using namespace std;
int M,k_; int L[64],cnt_[64],cur[64]; bool used[256]; vector<int> lab[64], num[64];
map<array<int,3>,long long> hits; long long ndeals=0; long long shown=0;
// exact cover of groups
int K,N,mm; vector<int> topLegs; vector<vector<int>> plab, pnum; // projected
bool groupsearch(vector<int>& rest, int groupsLeft){
  if(rest.empty()) return groupsLeft==0;
  if(groupsLeft==0) return false;
  // build one group containing rest[0]: choose subset of rest (including rest[0]) covering labels 1..N exactly once, numbers 1..N once
  vector<int> labUse(N+1,0), numUse(N+1,0);
  function<bool(int,int,vector<int>&)> pick=[&](int idx,int covered, vector<int>& chosen)->bool{
    if(covered==N){ // group complete; check numbers all covered (automatically since counts equal)
      vector<int> nr; vector<bool> inC(rest.size(),false); for(int c:chosen) inC[c]=true; for(size_t i=0;i<rest.size();i++) if(!inC[i]) nr.push_back(rest[i]);
      return groupsearch(nr, groupsLeft-1); }
    for(size_t i=(chosen.empty()?0:idx); i<rest.size(); i++){ if(chosen.empty() && i!=0) break;
      int g=rest[i]; bool ok=true; for(int x:plab[g]) if(labUse[x]) {ok=false;break;} if(!ok) continue; for(int x:pnum[g]) if(numUse[x]){ok=false;break;} if(!ok) continue;
      for(int x:plab[g]) labUse[x]=1; for(int x:pnum[g]) numUse[x]=1; chosen.push_back(i);
      bool r=pick(i+1,covered+plab[g].size(),chosen);
      chosen.pop_back(); for(int x:plab[g]) labUse[x]=0; for(int x:pnum[g]) numUse[x]=0; if(r) return true; }
    return false; };
  vector<int> ch; return pick(0,0,ch); }
void test(){
  ndeals++;
  for(int m=0;m<=M;m++) for(int k=2;k<=M;k++){ if((M-m)%k) continue; int n=(M-m)/k; if(n<2) continue;
    // bottom legs: legs with all labels <= m; they must use numbers exactly 1..m and labels 1..m
    vector<int> top; int bl=0; bool okb=true; vector<int> bn;
    for(int i=0;i<k_;i++){ bool allLow=true, anyLow=false; for(int x:lab[i]) { if(x<=m) anyLow=true; else allLow=false; }
      if(allLow){ bl+=lab[i].size(); for(int w:num[i]) if(w>m) okb=false; } else { top.push_back(i); } }
    if(!okb || bl!=m) continue;
    // projection
    bool okp=true; plab.assign(k_,{}); pnum.assign(k_,{});
    for(int i:top){ int prev=0; int prevw=1<<30;
      for(size_t j=0;j<lab[i].size();j++){ int x=lab[i][j], w=num[i][j]; if(x<=m||w<=m){okp=false;break;}
        int px=(x-m+k-1)/k, pw=(w-m+k-1)/k; int pprev= j==0?0:plab[i].back();
        if(abs(px-pprev)!=pw){okp=false;break;} int dir=(x>(j==0?0:lab[i][j-1]))?1:-1; if((px>pprev?1:-1)!=dir){okp=false;break;}
        if(pw>=prevw){okp=false;break;} prevw=pw; plab[i].push_back(px); pnum[i].push_back(pw); }
      if(!okp) break; }
    if(!okp) continue;
    K=k; N=n; vector<int> rest=top;
    if(groupsearch(rest,k)){ hits[{M,m,k}]++; if(k!=2*m+1 && shown<20){ shown++; printf("NONSTANDARD M=%d m=%d k=%d n=%d:",M,m,k,n); for(int i=0;i<k_;i++){ printf(" ["); for(size_t j=0;j<num[i].size();j++) printf("%s%+d",j?" ":"",(lab[i][j]>(j?lab[i][j-1]:0)?1:-1)*num[i][j]); printf("]"); } printf("\n"); } } } }
void rec(int t){
  if(t==0){ test(); return; }
  for(int i=0;i<k_;i++){ if(cnt_[i]==L[i]) continue; if(cnt_[i]==0 && i>0 && L[i-1]==L[i] && cnt_[i-1]==0) continue;
    for(int sg=0;sg<(cnt_[i]>0?2:1);sg++){ int x=(cnt_[i]==0||sg==1)?cur[i]+t:cur[i]-t; if(x<1||x>M||used[x]) continue;
      int old=cur[i]; cur[i]=x; used[x]=1; cnt_[i]++; lab[i].push_back(x); num[i].push_back(t); rec(t-1); lab[i].pop_back(); num[i].pop_back(); cnt_[i]--; used[x]=0; cur[i]=old; } } }
vector<int> part;
void gen(int rem,int mx){ if(rem==0){ if(getenv("NOLEAF")) for(int x:part) if(x==1) return; k_=part.size(); for(int i=0;i<k_;i++){L[i]=part[i];cnt_[i]=0;cur[i]=0;lab[i].clear();num[i].clear();} memset(used,0,sizeof used); rec(M); return; }
  for(int x=min(rem,mx);x>=1;x--){ part.push_back(x); gen(rem-x,x); part.pop_back(); } }
int main(int argc,char**argv){ M=atoi(argv[1]); gen(M,M); printf("M=%d deals=%lld\n",M,ndeals); for(auto&h:hits) printf("  m=%d k=%d%s : %lld window gluings\n",h.first[1],h.first[2],h.first[2]==2*h.first[1]+1?"":" (k!=2m+1)",h.second); }
