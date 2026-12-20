// Random large cases: sample a nonincreasing graphical b on M vertices (degree sequence of G(M,p), sorted),
// then search for a shift-closed realisation (rod vector t) by simulated annealing on f(t) = sum_v |deg_t(v)-b_v|.
// Moves: one rod +-1, or two rods each +-1.  Reports found / not found within the step budget.
// ./anneal M N seed [steps]      (STDIN=1: read the N sequences from standard input instead)
#include <bits/stdc++.h>
using namespace std;
int M; mt19937_64 rng;
int main(int argc,char**argv){ M=atoi(argv[1]); int N=atoi(argv[2]); rng.seed(atoi(argv[3])); long long STEPS=argc>4?atoll(argv[4]):20000000;
  int found=0, miss=0;
  for(int s=0;s<N;s++){
    vector<int> b(M,0);
    if(getenv("STDIN")){ for(int i=0;i<M;i++) if(scanf("%d",&b[i])!=1) return 0; } else {
    double p=uniform_real_distribution<double>(0.05,0.95)(rng);
    for(int i=0;i<M;i++)for(int j=i+1;j<M;j++) if(uniform_real_distribution<double>(0,1)(rng)<p){b[i]++;b[j]++;} }
    sort(b.rbegin(),b.rend());
    vector<int> t(M,0), dg(M,0); // t[d], d=1..M-1
    auto f=[&](){int r=0; for(int v=0;v<M;v++) r+=abs(dg[v]-b[v]); return r;};
    auto apply=[&](int d,int s){ // s=+1 lengthen, -1 shorten
      if(s==1){ dg[t[d]]++; dg[t[d]+d]++; t[d]++; } else { t[d]--; dg[t[d]]--; dg[t[d]+d]--; } };
    int cur=f(); double T=2.0; long long it=0;
    while(cur>0 && it<STEPS){ it++;
      T=max(0.05,2.0*(1-(double)(it%2000000)/2000000));
      int k=(rng()%3==0)?2:1; int ds[2],ss[2]; bool ok=true;
      for(int q=0;q<k;q++){ ds[q]=1+rng()%(M-1); ss[q]=(rng()&1)?1:-1;
        if(q==1&&ds[1]==ds[0]){ok=false;break;}
        int nt=t[ds[q]]+ss[q]; if(nt<0||nt>M-ds[q]){ok=false;break;} }
      if(!ok) continue;
      for(int q=0;q<k;q++) apply(ds[q],ss[q]);
      int nf=f(); int D=nf-cur;
      if(D<=0 || uniform_real_distribution<double>(0,1)(rng)<exp(-D/T)) cur=nf;
      else for(int q=k-1;q>=0;q--) apply(ds[q],-ss[q]);
    }
    if(cur==0) found++; else { miss++; printf("not found (f=%d): ",cur); for(int x:b)printf("%d ",x); printf("\n"); }
  }
  printf("M=%d samples %d found %d not found %d\n",M,N,found,miss);
}
