// For every rooted tree with s nodes: the least top number M such that the s-1 non-root nodes
// get different numbers in [1,M] (root 0) whose edge lengths are the same set.  Tries M=s-1
// (that is graceful with 0 on the root), then M=s, s+1, ...
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
using namespace std;
static int s, par[64], lab[64]; static bool usedL[200], usedD[200]; static long nodes_;
static int M, need; // need = number of values used by labels (s-1)
static int inL[200], inD[200];
// values: each v in 1..M is either taken as label and as length, or as neither
static bool rec(int i,int used){   // assign node i; used = size of (labels union lengths)
  if(i==s) return true;
  int p=lab[par[i]];
  for(int x=M;x>=1;x--){ if(usedL[x])continue; int d=abs(x-p); if(!d||usedD[d])continue;
    int nu=used+(!usedD[x]&&!usedL[x]) + (d!=x && !usedL[d] && !usedD[d]);
    if(nu>need)continue;
    usedL[x]=1;usedD[d]=1;lab[i]=x;
    if(rec(i+1,nu))return true;
    usedL[x]=0;usedD[d]=0; }
  return false;
}
int main(int argc,char**argv){
  int smax=atoi(argv[1]);
  for(s=2;s<=smax;s++){
    // Beyer-Hedetniemi level sequences
    vector<int> L(s); for(int i=0;i<s;i++)L[i]=i;
    long trees=0; map<int,long> hist; int worst=0; vector<int> wt;
    while(true){
      trees++;
      int last[64]; for(int i=0;i<s;i++){ last[L[i]]=i; par[i]=i?last[L[i]-1]:-1; }
      int ex=-1; for(int e=0;e<6;e++){ M=s-1+e; need=s-1; lab[0]=0; for(int x=0;x<=M;x++)usedL[x]=usedD[x]=0; if(rec(1,0)){ex=e;break;} }
      hist[ex]++; if(ex>worst||(ex==worst&&wt.empty()&&ex>0)){worst=ex;wt=L;}
      int p=s-1; while(p>0&&L[p]==1)p--; if(p==0)break;
      int q=p-1; while(L[q]!=L[p]-1)q--; for(int i=p;i<s;i++)L[i]=L[i-(p-q)];
    }
    printf("s=%2d rooted trees %7ld:",s,trees); for(auto&h:hist)printf("  M=s-1%+d: %ld",h.first,h.second);
    if(!wt.empty()){printf("   first worst (depths in preorder):");for(int d:wt)printf(" %d",d);} printf("\n"); fflush(stdout);
  }
}
