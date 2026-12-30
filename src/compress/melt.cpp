// Melt and freeze (the helm's pilot, 30 Dec 2026). g++ -O2 -fopenmp -o melt melt.cpp && ./melt "0-1 1-2 ..." RUNS SWEEPS
// Numbers 0..N on the nodes, swap two at a time, energy = number of missing edge lengths. Slow cooling from T=1.5 to T=0.12.
// Per node, over the runs that end graceful: mean time (0..1) of its last change of number; how far out its number is (0 middle, 1 an end); counts of |2x-N|.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
int main(int c,char**v){
  vector<array<int,2>>E; int n=0; {stringstream s(v[1]); int a,b; char d; while(s>>a>>d>>b){E.push_back({a,b}); n=max(n,max(a,b)+1);}}
  int R=atoi(v[2]),S=atoi(v[3]),N=n-1; vector<vector<int>>inc(n); for(int i=0;i<N;i++) for(int k:{0,1}) inc[E[i][k]].push_back(i);
  vector<double>T(n),O(n); vector<vector<int>>H(n,vector<int>(n)); int ok=0;
  #pragma omp parallel for schedule(dynamic)
  for(int r=0;r<R;r++){
    mt19937_64 g(1000+r); uniform_real_distribution<double>U(0,1); vector<int>x(n),cnt(n),last(n); iota(x.begin(),x.end(),0); shuffle(x.begin(),x.end(),g);
    auto len=[&](int i){return abs(x[E[i][0]]-x[E[i][1]]);}; int e=N; for(int i=0;i<N;i++) if(!cnt[len(i)]++) e--;
    int t=0; for(;t<S&&e;t++){ double temp=1.5*pow(.12/1.5,double(t)/S);
      for(int q=0;q<n&&e;q++){ int a=g()%n,b=g()%n; if(a==b) continue; int e0=e; vector<int>I=inc[a]; for(int i:inc[b]) if(E[i][0]!=a&&E[i][1]!=a) I.push_back(i);
        for(int i:I) if(!--cnt[len(i)]) e++; swap(x[a],x[b]); for(int i:I) if(!cnt[len(i)]++) e--;
        if(e>e0&&U(g)>=exp((e0-e)/temp)){ for(int i:I) if(!--cnt[len(i)]) e++; swap(x[a],x[b]); for(int i:I) if(!cnt[len(i)]++) e--; }
        else last[a]=last[b]=t; } }
    if(e) continue;
    #pragma omp critical
    { ok++; for(int i=0;i<n;i++){T[i]+=double(last[i])/t; O[i]+=abs(2*x[i]-N)/double(N); H[i][abs(2*x[i]-N)]++;} }
  }
  printf("runs %d graceful %d\n",R,ok); for(int i=0;i<n;i++){ double h=0; for(int k:H[i]) if(k) h-=double(k)/ok*log2(double(k)/ok);
    printf("%d deg %d settle %.3f outward %.3f spread_bits %.2f\n",i,(int)inc[i].size(),T[i]/ok,O[i]/ok,h);} }
