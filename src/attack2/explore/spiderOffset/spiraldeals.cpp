// Enumerate spiral deals of S(L,T): long leg (leg 0) zigzag starting 0 -> m (up, down, up, ...), T legs free;
// at the end require the last step of the long leg to have length 1 (no core hole).
// (TOPM=1: the long leg must start 0 -> m.)  A zigzag long leg is the canonical spiral of its label set iff it is zigzag and its lengths
// decrease, which the deal guarantees.  (Top holes would make it start below m; those are excluded here.)
// Usage: spiraldeals T1 .. Tk -- L MAXOUT        prints one line per deal: T-legs' labels separated by '|'
#include <bits/stdc++.h>
using namespace std;
int K,m; int pos_[64], rem_[64], len_[64], cnt_[64]; bool used_[1024]; long long found=0, MAXOUT;
vector<int> lab_[64];
void rec(int t){
  if(found>=MAXOUT) return;
  if(t==0){ int s=lab_[0].size(); if(!getenv("NOCORE") && s>=2 && abs(lab_[0][s-1]-lab_[0][s-2])!=1) return; if(s==1 && lab_[0][0]!=1) return;
    found++; for(int k=1;k<K;k++){ if(k>1) printf("|"); for(size_t j=0;j<lab_[k].size();j++) printf("%s%d",j?",":"",lab_[k][j]); } printf("\n"); return; }
  for(int i=0;i<K;i++){ if(!rem_[i]) continue;
    bool dup=false; for(int j=1;j<i;j++) if(rem_[j]==rem_[i]&&pos_[j]==pos_[i]&&len_[j]==len_[i]&&cnt_[j]==cnt_[i]&&cnt_[i]==0){dup=true;break;} if(dup) continue;
    for(int s=-1;s<=1;s+=2){
      if(i==0){ if(cnt_[0]==0 && getenv("TOPM") && t!=m) continue; int want=(cnt_[0]%2==0)?1:-1; if(s!=want) continue; }
      else if(cnt_[i]==0 && s<0) continue;
      int x=pos_[i]+s*t; if(x<1||x>m||used_[x]) continue;
      int op=pos_[i]; pos_[i]=x; rem_[i]--; cnt_[i]++; used_[x]=1; lab_[i].push_back(x);
      rec(t-1);
      lab_[i].pop_back(); used_[x]=0; cnt_[i]--; rem_[i]++; pos_[i]=op; if(found>=MAXOUT) return; } }
}
int main(int argc,char**argv){ vector<int> T; int i=1; for(;i<argc && string(argv[i])!="--";i++) T.push_back(atoi(argv[i])); int L=atoi(argv[i+1]); MAXOUT=atoll(argv[i+2]);
  K=T.size()+1; m=L; for(int x:T) m+=x; len_[0]=L; rem_[0]=L; for(size_t j=0;j<T.size();j++){ len_[j+1]=T[j]; rem_[j+1]=T[j]; }
  rec(m); fprintf(stderr,"L=%d m=%d deals=%lld\n",L,m,found); }
