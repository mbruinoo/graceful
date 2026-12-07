// Exhaustive enumeration of top blocks of k legs of length 3 at offset m.
// Key fact: since L1>L2>L3 on each leg, the largest unused length is always the L1 of a new leg,
// so legs are placed whole, in decreasing order of L1 (canonical: each block found exactly once).
// Usage: ./enum3 m k [dumpfile]
// Prints: count, #non-zigzag, #with bands violated, #nontrivial splits, split-bound violations.
#include <bits/stdc++.h>
using namespace std;
int m,k,N,LO,HI; // values LO..HI
vector<char> lab, len;
vector<array<int,3>> legs;
long long cnt=0, nonzig=0, badband=0, splitblocks=0, splitviol=0, nsplits=0;
FILE* dump=nullptr; long long dumped=0;
bool isSplit(int T){
  for(auto&l:legs){
    int xs[3]={l[0],l[1],l[2]};
    for(int s=0;s<2;s++){
      int a=xs[s],b=xs[s+1]; int big=max(a,b),sm=min(a,b),L=big-sm;
      int sumAbove=(sm>T)+(L>T), resAbove=(big>T);
      if(sumAbove!=resAbove) return false;
    }
  }
  return true;
}
void record(){
  cnt++;
  bool allzig=true;
  for(auto&l:legs) if(!(l[1]<l[2]&&l[2]<l[0])) allzig=false;
  if(!allzig) nonzig++;
  if(k==2*m+1){
    for(auto&l:legs){
      if(!(l[1]>=m+1&&l[1]<=3*m+1&&l[2]>=3*m+2&&l[2]<=5*m+2&&l[0]>=5*m+3&&l[0]<=7*m+3)) {badband++;break;}
      int L2=l[0]-l[1],L3=l[2]-l[1]; if(!(L3>=m+1&&L3<=3*m+1&&L2>=3*m+2&&L2<=5*m+2)){badband++;break;}
    }
  }
  bool any=false; vector<int> Ts;
  for(int T=m+1;T<HI;T++) if(isSplit(T)){ any=true; nsplits++; Ts.push_back(T); if(2*k>3*(T-m)) splitviol++; }
  if(any) splitblocks++;
  if(dump && any && dumped<200000){ dumped++;
    fprintf(dump,"%d %d",m,k); for(auto&l:legs) fprintf(dump," %d %d %d",l[0],l[1],l[2]);
    fprintf(dump," |"); for(int T:Ts) fprintf(dump," %d",T); fprintf(dump,"\n"); }
}
void dfs(int placed){
  if(placed==k){ record(); return; }
  int l1=HI; while(l1>=LO && len[l1]) l1--;
  int x1=l1; if(lab[x1]) return;
  lab[x1]=1; len[l1]=1;
  for(int L2=l1-1;L2>=LO;L2--){ if(len[L2]) continue;
    for(int s2=-1;s2<=1;s2+=2){ int x2=x1+s2*L2; if(x2<LO||x2>HI||lab[x2]) continue;
      lab[x2]=1; len[L2]=1;
      for(int L3=L2-1;L3>=LO;L3--){ if(len[L3]) continue;
        for(int s3=-1;s3<=1;s3+=2){ int x3=x2+s3*L3; if(x3<LO||x3>HI||lab[x3]) continue;
          lab[x3]=1; len[L3]=1; legs.push_back({x1,x2,x3});
          dfs(placed+1);
          legs.pop_back(); lab[x3]=0; len[L3]=0; }
      }
      lab[x2]=0; len[L2]=0; }
  }
  lab[x1]=0; len[l1]=0;
}
int main(int argc,char**argv){
  m=atoi(argv[1]); k=atoi(argv[2]); if(argc>3) dump=fopen(argv[3],"w");
  LO=m+1; HI=m+3*k; lab.assign(HI+2,0); len.assign(HI+2,0);
  dfs(0);
  printf("m=%d k=%d blocks=%lld nonzigzag=%lld bandviol(k=2m+1)=%lld blocks_with_nontrivial_split=%lld splits=%lld splitbound_viol=%lld\n",
    m,k,cnt,nonzig,badband,splitblocks,nsplits,splitviol);
  if(dump) fclose(dump);
}
