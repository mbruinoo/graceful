// referee: every low/high numbering of the spider with k legs of 2 nodes (legs interchangeable, so a_i increasing)
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <thread>
#include <vector>
#include <atomic>
int k,n;
void rec(int i,unsigned used,int*cnt,int lowbase,int*a,int&best){
  if(i==k){ for(int x=0;x<=k;x++) if(!(used>>x&1)){
      int c=lowbase+x; int h[64]={0}; for(int l=1;l<n;l++)h[l]=cnt[l];
      for(int j=0;j<k;j++)h[abs(c-a[j])]++;
      int N=0,m=0; for(int t=n-1;t>=0;t--){ int e=abs(N-(n-1-t)); if(e>m){m=e; if(m>=best)break;} N+=h[t]; }
      if(m<best)best=m; } return; }
  for(int x=0;x<=k;x++) if(!(used>>x&1)){ int l=abs(a[i]-lowbase-x); cnt[l]++; rec(i+1,used|1u<<x,cnt,lowbase,a,best); cnt[l]--; }
}
int main(){
 for(k=1;k<=11;k++){ n=2*k+1; int res[2];
  for(int p=0;p<2;p++){ // p=0: {c,b} low; p=1: {a} low
    int lowbase=p?k:0; int a[32]; for(int i=0;i<k;i++)a[i]=p?i:k+1+i;
    std::atomic<int> nx{0}; std::vector<std::thread> th; int b[4]={999,999,999,999};
    for(int w=0;w<4;w++) th.emplace_back([&,w]{int x; while((x=nx++)<=k){int cnt[64]={0};cnt[abs(a[0]-lowbase-x)]++; rec(1,1u<<x,cnt,lowbase,a,b[w]);}});
    for(auto&t:th)t.join(); res[p]=*std::min_element(b,b+4); }
  printf("k=%d min(cb low)=%d min(a low)=%d claim=%d\n",k,res[0],res[1],k>2?(k-2+5)/6:0); fflush(stdout);
 }
}
