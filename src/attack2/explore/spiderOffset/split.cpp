// SPLIT DEALS.  Spider S(L,T): long leg of length L (leg 0) plus legs T.  m = L + |T|, centre at label 0.
// A split deal with threshold A (low = labels <= A, high = labels > A) is a valid deal such that
//   * the long leg is zigzag and starts 0 -> m: up moves land high, down moves land low;
//   * every T-leg starts 0 -> low, then low -> high (up), high -> low (down), ... alternately;
//   * no core hole: the last two labels of the long leg are consecutive integers.
// Usage: split T1 T2 ... -- LMIN LMAX     (prints for each L whether a split deal exists, and one deal)
#include <bits/stdc++.h>
using namespace std;
int K,m,A; int pos_[64], rem_[64], len_[64], cnt_[64]; bool used_[1024]; long long nodes, LIMIT=200000000LL;
vector<int> lab_[64], nums[64];
bool corecheck(){ int s=lab_[0].size(); if(s<2) return false; return abs(lab_[0][s-1]-lab_[0][s-2])==1; }
int rec(int t){
  if(t==0) return corecheck()?1:0; if(++nodes>LIMIT) return -1;
  for(int i=0;i<K;i++){ if(!rem_[i]) continue;
    bool dup=false; for(int j=1;j<i;j++) if(i>0&&rem_[j]==rem_[i]&&pos_[j]==pos_[i]&&len_[j]==len_[i]&&cnt_[j]==cnt_[i]){dup=true;break;} if(dup) continue;
    int x;
    if(i==0){ if(cnt_[0]==0 && t!=m) continue; x = (cnt_[0]%2==0)? pos_[0]+t : pos_[0]-t; if(cnt_[0]%2==0 && x<=A) continue; if(cnt_[0]%2==1 && x>A) continue; }
    else { if(cnt_[i]==0){ x=t; if(x>A) continue; } else if(cnt_[i]%2==1){ x=pos_[i]+t; if(x<=A) continue; } else { x=pos_[i]-t; if(x>A) continue; } }
    if(x<1||x>m||used_[x]) continue;
    int op=pos_[i]; pos_[i]=x; rem_[i]--; cnt_[i]++; used_[x]=1; lab_[i].push_back(x); nums[i].push_back(t);
    int r=rec(t-1); if(r==1) return 1;
    lab_[i].pop_back(); nums[i].pop_back(); used_[x]=0; cnt_[i]--; rem_[i]++; pos_[i]=op; if(r<0) return -1; }
  return 0; }
int solve(int L,const vector<int>&T){ K=T.size()+1; m=L; for(int x:T) m+=x;
  for(A=1;A<m;A++){ len_[0]=L; rem_[0]=L; pos_[0]=0; cnt_[0]=0; lab_[0].clear(); nums[0].clear();
    for(size_t i=0;i<T.size();i++){ len_[i+1]=T[i]; rem_[i+1]=T[i]; pos_[i+1]=0; cnt_[i+1]=0; lab_[i+1].clear(); nums[i+1].clear(); }
    memset(used_,0,sizeof used_); nodes=0; int r=rec(m); if(r==1) return 1; }
  return 0; }
int main(int argc,char**argv){ vector<int> T; int i=1; for(;i<argc && string(argv[i])!="--";i++) T.push_back(atoi(argv[i])); int LMIN=atoi(argv[i+1]), LMAX=atoi(argv[i+2]);
  bool quiet=getenv("QUIET")!=0;
  for(int L=LMIN;L<=LMAX;L++){ int r=solve(L,T); printf("L=%d m=%d %s",L,m,r?"SPLIT":"none"); if(r){ printf(" A=%d |",A); for(int k=1;k<K;k++){ printf(" T:"); for(size_t j=0;j<lab_[k].size();j++) printf("%s%d",j?",":"",lab_[k][j]); } if(!quiet){ printf(" | long:"); for(int x:lab_[0]) printf(" %d",x);} } printf("\n"); fflush(stdout);} }
