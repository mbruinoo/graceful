// run the statement itself: find a k-gracious labelling of large trees with < k leaves at every node
// input: n k, then n-1 edges. local search: change one value or swap two; cost = L1 distance to wanted counts.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
using namespace std;
int main(){
  int n,k; long tot=0,bad=0;
  while(scanf("%d %d",&n,&k)==2){
    vector<vector<int>>A(n); for(int i=0;i<n-1;i++){int a,b;scanf("%d %d",&a,&b);A[a].push_back(b);A[b].push_back(a);}
    vector<int>s(n,0),st={0}; s[0]=1; while(!st.empty()){int v=st.back();st.pop_back();for(int w:A[v])if(!s[w]){s[w]=-s[v];st.push_back(w);}}
    mt19937 g(n*31+k); bool ok=false;
    for(int rs=0;rs<20&&!ok;rs++){
      vector<int>x(n),cn(k,0),cl(k,0); for(int j=0;j<n;j++)cn[j%k]--; for(int j=1;j<n;j++)cl[j%k]--;
      auto len=[&](int a,int b){return ((s[a]*(x[a]-x[b]))%k+k)%k;};
      for(int v=0;v<n;v++){x[v]=g()%k;cn[x[v]]++;}
      for(int v=0;v<n;v++)for(int w:A[v])if(v<w)cl[len(v,w)]++;
      long cost=0; for(int i=0;i<k;i++)cost+=abs(cn[i])+abs(cl[i]);
      auto bump=[&](vector<int>&c,int i,int d){cost-=abs(c[i]);c[i]+=d;cost+=abs(c[i]);};
      auto set=[&](int v,int y){ for(int w:A[v])bump(cl,len(v,w),-1); bump(cn,x[v],-1); x[v]=y; bump(cn,y,1); for(int w:A[v])bump(cl,len(v,w),1);};
      for(long it=0;it<3000000&&cost;it++){
        long c0=cost; int v=g()%n;
        if(g()&1){int old=x[v];set(v,g()%k); if(cost>c0&&g()%2000)set(v,old);}
        else{int w=g()%n;int a=x[v],b=x[w];set(v,b);set(w,a); if(cost>c0&&g()%2000){set(w,b);set(v,a);}}
      }
      if(!cost){ // independent verification
        vector<int>a(k,0),b(k,0); for(int v=0;v<n;v++)a[x[v]]++; for(int j=0;j<n;j++)a[j%k]--; for(int j=1;j<n;j++)b[j%k]--;
        for(int v=0;v<n;v++)for(int w:A[v])if(s[v]==1)b[((x[v]-x[w])%k+k)%k]++;
        ok=true; for(int i=0;i<k;i++)if(a[i]||b[i])ok=false;
      }
    }
    tot++; if(!ok){bad++; printf("NOT FOUND n=%d k=%d\n",n,k);} fflush(stdout);
  }
  printf("%ld trees, %ld not found\n",tot,bad);
}
