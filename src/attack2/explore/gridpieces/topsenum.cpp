// deal.cpp: own DFS for valid deals of a spider (centre 0, labels/lengths 1..N,
// lengths strictly decrease outward along each leg).
// usage: ./deal maxnodes leg1 leg2 ...   -> prints FOUND + legs' label sequences, NONE, or CAP
// Numbers dealt from N down to 1; each goes to one leg (its next edge).
#include <bits/stdc++.h>
using namespace std;
int ALL=0,PRINT=0,ZIG=0; long long nsol=0; int N,K; vector<int> len, tip, done_; vector<char> used; long long nodes=0, cap;
vector<vector<int>> lab;
bool dfs(int d){
  if(d==0){ if(ALL){ nsol++; if(PRINT){for(int i=0;i<K;i++){printf("|");for(int v:lab[i])printf(" %d",v);} printf("\n");} return false;} return true;}
  if(++nodes>cap) throw 1;
  // prune: max unused label must still be reachable by a number <= d
  int U=N; while(U>0 && used[U]) U--;
  if(U>0){ bool ok=false;
    for(int i=0;i<K && !ok;i++) if(done_[i]<len[i]){
      if(done_[i]==0){ if(U<=d) ok=true; }
      else if(abs(U-tip[i])<=d) ok=true; }
    if(!ok) return false; }
  for(int i=0;i<K;i++){
    if(done_[i]>=len[i]) continue;
    if(done_[i]==1 && len[i]==2 && getenv("TOPS")==nullptr){} 
    if(done_[i]==0){ // symmetry: among identical unstarted legs only the first
      bool skip=false; for(int j=0;j<i;j++) if(len[j]==len[i]&&done_[j]==0){skip=true;break;}
      if(skip) continue; }
    // remaining edges of this leg must fit: needs len-done-1 numbers below d
    if(len[i]-done_[i]-1 > d-1) continue;
    for(int s=1;s>=-1;s-=2){
      if(done_[i]==0 && s<0) continue;
      if(ZIG && i==0 && done_[i]>0){ int prev = done_[i]>=2 ? lab[i][done_[i]-2] : 0; int dir = tip[i]>prev?1:-1; if(s==dir) continue; }
      int v=tip[i]+s*d; if(v<1||v>N||used[v]) continue;
      used[v]=1; int ot=tip[i]; tip[i]=v; done_[i]++; lab[i].push_back(v);
      if(dfs(d-1)) return true;
      used[v]=0; tip[i]=ot; done_[i]--; lab[i].pop_back();
    }
  }
  return false;
}
int main(int argc,char**argv){
  cap=atoll(argv[1]); if(getenv("ALL"))ALL=1; if(getenv("ZIG"))ZIG=1; if(getenv("PRINT"))PRINT=1; for(int i=2;i<argc;i++) len.push_back(atoi(argv[i]));
  sort(len.rbegin(),len.rend()); K=len.size(); N=0; for(int x:len) N+=x;
  tip.assign(K,0); done_.assign(K,0); used.assign(N+1,0); lab.assign(K,{});
  int start=N; if(getenv("TOPS")){ for(int i=1;i<K;i++){ int v=N-i+1; tip[i]=v; used[v]=1; done_[i]=1; lab[i].push_back(v);} start=N-(K-1);} 
  try{ if(dfs(start)){ printf("FOUND nodes=%lld",nodes); for(int i=0;i<K;i++){printf(" |");for(int v:lab[i])printf(" %d",v);} printf("\n"); }
       else printf("NONE nodes=%lld sols=%lld\n",nodes,nsol);
  }catch(int){ printf("CAP nodes=%lld\n",nodes); }
}
