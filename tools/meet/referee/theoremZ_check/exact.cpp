// Own exact search, knowing nothing of the note. Input lines "b m par_1..par_m": node 0 = p, node 1 = v,
// par_i < i; b more leaves at p; N = m + b edges. Is there a graceful labelling with v on 0?
// First, turned over, p on 0 and v on N: then the other nodes need numbers whose set is the set of their
// lengths (pruned exhaustively: an unmatched number or length needs a later node to match it).
// If that finds nothing, random restarts with p on any number.
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <random>
int N,m,q,par[64],lab[64],ord_[64][200],open_; long long budget; bool used[200],len_[200]; std::mt19937 R(1);
bool paid(int i){
  if(i>m) return open_==0;
  if(--budget<0) return false;
  for(int x=N-1;x>=1;x--){ if(used[x])continue; int d=std::abs(x-lab[par[i]]); if(len_[d])continue;
    int o=open_; used[x]=true; open_ += len_[x]?-1:1; len_[d]=true; open_ += used[d]?-1:1;
    bool r = open_ <= 2*(m-i) && (lab[i]=x, paid(i+1));
    used[x]=false; len_[d]=false; open_=o; if(r)return true; }
  return false; }
// p on 1, v on N, a child c of v on 0: the rest on 2..N-1, and {number - 1} must equal {length}
int cc;
bool paid1(int i){
  if(i==cc) return paid1(i+1);
  if(i>m) return open_==0;
  if(--budget<0) return false;
  for(int x=N-1;x>=2;x--){ int n=x-1; if(used[n])continue; int d=std::abs(x-lab[par[i]]); if(len_[d])continue;
    int o=open_; used[n]=true; open_ += len_[n]?-1:1; len_[d]=true; open_ += used[d]?-1:1;
    bool r = open_ <= 2*(m-i)+2 && (lab[i]=x, paid1(i+1));
    used[n]=false; len_[d]=false; open_=o; if(r)return true; }
  return false; }
bool go(int i){
  if(--budget<0) return false;
  if(i>m){ static int cnt[200]; for(int d=1;d<=N;d++)cnt[d]=0;
    for(int s=0;s<=N;s++) if(!used[s]) { int d=std::abs(s-q); if(len_[d]||cnt[d]++) return false; }
    return true; }
  for(int j=0;j<=N;j++){ int x=ord_[i][j]; if(used[x])continue; int d=std::abs(x-lab[par[i]]); if(len_[d])continue;
    used[x]=len_[d]=true; lab[i]=x; bool r=go(i+1); used[x]=len_[d]=false; if(r)return true; }
  return false; }
int main(){ int b; long ok=0,no=0,other=0;
  while(scanf("%d %d",&b,&m)==2){ for(int i=1;i<=m;i++) if(scanf("%d",&par[i])!=1) return 1;
    N=m+b; for(int x=0;x<=N;x++)used[x]=len_[x]=false;
    lab[0]=0; lab[1]=N; used[N]=len_[N]=true; open_=0; budget=400000000; bool found=paid(2);
    for(int c=2;c<=m&&!found;c++){ if(par[c]!=1) continue; cc=c;
      for(int x=0;x<=N;x++)used[x]=len_[x]=false;
      lab[0]=1; lab[1]=N; lab[c]=0; used[N-1]=len_[N-1]=true; len_[N]=true; open_=0; budget=100000000;
      found=paid1(2); if(found)other++; }
    if(!found){
      for(int t=0;t<3000&&!found;t++){ q = t%3==0 ? N-1 : 1+(int)(R()%N);
        for(int i=0;i<=m;i++){ for(int j=0;j<=N;j++)ord_[i][j]=j; std::shuffle(ord_[i],ord_[i]+N+1,R); }
        for(int x=0;x<=N;x++)used[x]=len_[x]=false;
        lab[0]=q; lab[1]=0; used[q]=used[0]=len_[q]=true; budget=30000; found=go(2); }
      if(found)other++; }
    if(found)ok++; else { no++; printf("NOTFOUND b=%d par",b); for(int i=1;i<=m;i++)printf(" %d",par[i]); printf("\n"); }
    if((ok+no)%500==0) printf("... found %ld, not found %ld\n",ok,no);
    fflush(stdout); }
  printf("done: found %ld (of them %ld with p not on N once v is turned to N), not found %ld\n",ok,other,no); }
