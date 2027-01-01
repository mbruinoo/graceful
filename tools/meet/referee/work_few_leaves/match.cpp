// min-conflicts: pair upper stubs with lower stubs so that the sums are exactly lo..lo+n-1 minus banned
#include <bits/stdc++.h>
using namespace std;
int main(){
  unsigned seed; int n; long lo; int nb;
  if(!(cin>>seed>>n>>lo>>nb)) return 1;
  vector<long> U(n),L(n); for(auto&x:U)cin>>x; for(auto&x:L)cin>>x;
  set<long> ban; for(int i=0;i<nb;i++){long s;cin>>s;ban.insert(s);} 
  int R=n+nb; mt19937 g(seed);
  vector<char> ok(R,1); for(long s:ban) ok[s-lo]=0;
  for(int rs=0;rs<6;rs++){
    // initial: pair sorted upper ascending with shuffled lower
    shuffle(L.begin(),L.end(),g);
    vector<int> c(R,0); long SH=5000; vector<int> out(20000,0);
    auto cost1=[&](long s,int d){ long k=s-lo; if(k<0||k>=R) return d>0?1+(int)(k<0?-k:k-R+1)/8:-(1+(int)(k<0?-k:k-R+1)/8);
      int before=c[k]; int cap=ok[k]?1:0; int after=before+d; return max(0,after-cap)-max(0,before-cap);};
    auto app=[&](long s,int d){ long k=s-lo; if(k>=0&&k<R)c[k]+=d;};
    int cost=0; for(int i=0;i<n;i++){long s=U[i]+L[i]; cost+=cost1(s,1); app(s,1);} 
    vector<long> tabu(n,0);
    for(long it=0;it<1500000 && cost>0;it++){
      int i; for(int t=0;;t++){ i=g()%n; long k=U[i]+L[i]-lo; if(k<0||k>=R||c[k]>(ok[k]?1:0)||t>4*n)break; }
      int best=INT_MAX,bj=-1,cnt=0;
      for(int j=0;j<n;j++){ if(j==i||L[j]==L[i])continue; long a=U[i]+L[i],b=U[j]+L[j],a2=U[i]+L[j],b2=U[j]+L[i];
        int d=0; d+=cost1(a,-1);app(a,-1); d+=cost1(b,-1);app(b,-1); d+=cost1(a2,1);app(a2,1); d+=cost1(b2,1);app(b2,1);
        app(a2,-1);app(b2,-1);app(a,1);app(b,1);
        if(tabu[j]>it && cost+d>0) continue;
        if(d<best){best=d;bj=j;cnt=1;} else if(d==best && g()%(++cnt)==0) bj=j; }
      if(g()%200==0){ bj=g()%n; if(bj==i)continue; best=INT_MAX; }
      if(bj<0)continue;
      int j=bj; long a=U[i]+L[i],b=U[j]+L[j];
      int d=0; d+=cost1(a,-1);app(a,-1); d+=cost1(b,-1);app(b,-1); swap(L[i],L[j]); d+=cost1(U[i]+L[i],1);app(U[i]+L[i],1); d+=cost1(U[j]+L[j],1);app(U[j]+L[j],1);
      cost+=d; tabu[i]=it+5+g()%10;
    }
    if(cost==0){ for(int i=0;i<n;i++) printf("%ld %ld\n",U[i],L[i]); return 0; }
    fprintf(stderr,"restart cost %d\n",cost);
  }
  return 2;
}
