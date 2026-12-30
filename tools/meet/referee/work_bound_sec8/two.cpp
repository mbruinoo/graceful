// section 9: k free nodes with two neighbours; y a permutation, the 2k lengths each value twice
#include <bits/stdc++.h>
using namespace std;
int k; vector<pair<int,int>> P; int uy[64],ul[64];
bool go(int i){ if(i==k) return true; auto[a,b]=P[i];
 for(int y=0;y<k;y++){ if(uy[y])continue; int l=(y-a+k)%k,h=(y-b+k)%k;
  ul[l]++;ul[h]++; if(ul[l]<=2&&ul[h]<=2){uy[y]=1; bool r=go(i+1); uy[y]=0; if(r){ul[l]--;ul[h]--;return true;}} ul[l]--;ul[h]--;}
 return false;}
bool solve(){memset(uy,0,sizeof uy);memset(ul,0,sizeof ul);return go(0);}
int main(){
 for(k=2;k<=5;k++){ long tot=0,bad=0,N=1; for(int i=0;i<2*k;i++)N*=k;
  for(long c=0;c<N;c++){long t=c;int s=0;P.assign(k,{0,0});for(auto&p:P){p.first=t%k;t/=k;p.second=t%k;t/=k;s+=p.first+p.second;} if(s%k)continue; tot++; bad+=!solve();}
  printf("k=%d exhaustive ordered: %ld fail of %ld (%.5f)\n",k,bad,tot,(double)bad/tot);}
 mt19937 g(7);
 for(int kk: {7,9,11,13}){k=kk; long bad=0,T=20000; for(long t=0;t<T;t++){P.assign(k,{0,0});int s=0;for(auto&p:P){p={int(g()%k),int(g()%k)};s+=p.first+p.second;} P[k-1].second=((P[k-1].second-s)%k+k)%k; bad+=!solve();} printf("k=%d sampled: %ld of %ld\n",k,bad,T); fflush(stdout);}
 // same difference h but first numbers not adding to 0
 for(k=2;k<=8;k+=2){ P.assign(k,{0,0}); P[0]={k/2,k/2}; int s=0; for(auto&p:P)s+=p.first+p.second; printf("k=%d common difference 0, sum z1=k/2, condition %d: solvable %d\n",k,s%k,solve()); }
 k=3; P={{0,0},{0,0},{1,2}}; printf("k=3 example solvable %d\n",solve());
}
