// Second program for Cahit's trees t(p,r), written without using cahit_tpr.py.
// t(p,r): centre c joined to a and b; a carries p leaves, b carries r leaves. n = p+r+3 nodes, numbers 0..n-1, c on 0.
// For each pair (a,b) of numbers, place the edge lengths from the longest down; a length d not yet used by c-a, c-b must be
// one of the four edges a±d, b±d. Every witness is rechecked from scratch as a tree with a graceful labelling.
//   g++ -O2 -o cahit_tpr2 cahit_tpr2.cpp && ./cahit_tpr2 23
// Compared with Cahit and with Van Bussel 2004 Theorem 3 by cahit_tpr_compare.py.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <algorithm>
using namespace std;
int n,A,B; vector<int> own; // own[x]: 0 free, 1 leaf of a, 2 leaf of b, 3 hub
vector<vector<int>> wit; int found;
void go(int d,int p){
  if(found==n-4) return;
  if(d==0){ if(p>=1&&p<=n-4&&wit[p].empty()){wit[p]=own;wit[p].push_back(A);wit[p].push_back(B);found++;} return; }
  if(d==A||d==B){ go(d-1,p); return; }
  int c[4]={A-d,A+d,B-d,B+d};
  for(int i=0;i<4;i++){ int x=c[i]; if(x<=0||x>=n||own[x])continue;
    own[x]=i<2?1:2; go(d-1,p+(i<2)); own[x]=0; }
}
bool verify(const vector<int>&w,int p){
  int a=w[n],b=w[n+1]; set<int> len{a,b}; int cp=0,cr=0;
  if(a==b) return false;
  for(int x=1;x<n;x++){ if(x==a||x==b)continue; if(w[x]==1){cp++;len.insert(abs(x-a));} else if(w[x]==2){cr++;len.insert(abs(x-b));} else return false;}
  return cp==p&&cr==n-3-p&&(int)len.size()==n-1&&*len.begin()==1&&*len.rbegin()==n-1;
}
int main(int c,char**v){ int N=c>1?atoi(v[1]):20;
  for(n=5;n<=N;n++){ wit.assign(n,{});found=0;own.assign(n,0);
    // the largest length n-1 needs numbers 0 and n-1: c is on 0, so a or b is on n-1
    for(int s=0;s<2;s++)for(int y=1;y<n-1;y++){A=s?y:n-1;B=s?n-1:y;own[A]=own[B]=3;go(n-1,0);own[A]=own[B]=0;}
    printf("n=%d not:",n);
    for(int p=1;p<=n-4;p++){int r=n-3-p; if(!wit[p].empty()&&!verify(wit[p],p)){puts("BAD WITNESS");return 1;}
      if(p<r)continue; if(wit[p].empty()!=wit[r].empty()){puts("ASYMMETRY");return 1;} if(wit[p].empty())printf(" t(%d,%d)",p,r);}
    printf("  | one odd, one even, yes:");
    for(int p=1;p<=n-4;p++){int r=n-3-p; if(p<r||(p+r)%2==0)continue; if(!wit[p].empty())printf(" t(%d,%d)[a=%d b=%d]",p,r,wit[p][n],wit[p][n+1]);}
    puts(""); fflush(stdout);
  }}
