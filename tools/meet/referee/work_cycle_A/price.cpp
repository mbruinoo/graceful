// min-plus pricing: cheapest closed walk of each length 1..k through each start; own code, referee cycle_A
#include <vector>
#include <cstring>
extern "C" void price(int n,int k,const double*w,double*val,int*walk){ // val[L-1][i], walk[(L-1)*n*k + i*k + pos]
  std::vector<std::vector<float>> D(k+1); std::vector<std::vector<int>> P(k+1);
  D[1].assign(w,w+(size_t)n*n);
  std::vector<float> W(w,w+(size_t)n*n);
  for(int L=2;L<=k;L++){ D[L].assign((size_t)n*n,1e9f); P[L].assign((size_t)n*n,0);
    for(int i=0;i<n;i++){ float*o=&D[L][(size_t)i*n]; int*pp=&P[L][(size_t)i*n]; const float*a=&D[L-1][(size_t)i*n];
      for(int m=0;m<n;m++){ float am=a[m]; const float*b=&W[(size_t)m*n];
        for(int j=0;j<n;j++){ float t=am+b[j]; bool q=t<o[j]; o[j]=q?t:o[j]; pp[j]=q?m:pp[j]; } } } }
  for(int L=1;L<=k;L++)for(int i=0;i<n;i++){ int e=i; int*wk=walk+((size_t)(L-1)*n+i)*k;
      val[(L-1)*n+i]=D[L][(size_t)i*n+i];
      for(int l=L;l>=2;l--){ e=P[l][(size_t)i*n+e]; wk[l-1]=e; } wk[0]=i; }
}
