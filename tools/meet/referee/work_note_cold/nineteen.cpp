// Proposition 5: alpha-labellings of the 19-vertex tree by position of r, up to symmetries of the tree. No balance identity used.
#include <bits/stdc++.h>
using namespace std;
// B-side: a,a2, d1<d2, e1<e2 on positions 0..5; A-side: r,d,e and ten leaves on 0..12.
long long match(int p,int usedA,unsigned sums,int*cap){ // give the A-positions, in order, a leaf edge
  while(p<13&&(usedA>>p&1))p++; if(p==13)return 1; long long c=0;
  for(int j=0;j<6;j++)if(cap[j]&&!(sums>>(p+j)&1)){cap[j]--;c+=match(p+1,usedA,sums|1u<<(p+j),cap);cap[j]++;} return c;}
int main(){long long cnt[13]={};
  for(int r=0;r<13;r++)for(int d=0;d<13;d++)if(d!=r)for(int e=0;e<13;e++)if(e!=r&&e!=d){
    int q[6]={0,1,2,3,4,5};do{ if(q[0]>q[1]||q[2]>q[3]||q[4]>q[5])continue; // q[0]<q[1] kills the r-swap
      int s[8]={r+q[0],r+q[1],d+q[0],e+q[1],d+q[2],d+q[3],e+q[4],e+q[5]};unsigned m=0;bool ok=1;for(int x:s){if(m>>x&1){ok=0;break;}m|=1u<<x;}if(!ok)continue;
      int cap[6];cap[q[0]]=cap[q[1]]=1;for(int i=2;i<6;i++)cap[q[i]]=2;cnt[r]+=match(0,1<<r|1<<d|1<<e,m,cap);}while(next_permutation(q,q+6));}
  for(int r=0;r<13;r++)printf("r at %d: %lld\n",r,cnt[r]);}
