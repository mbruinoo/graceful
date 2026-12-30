// from k-gracious f to the nearest K-gracious g: nodes whose value (mod k for K=2k; exact 0..m for K=k+1>n) differ.
// usage: dist n  < trees ; k1,K pairs: (ceil(n/2),2ceil(n/2)) and (n,n+1)
#include "lab.h"
int main(){ Tree T; int id=0; mt19937 rng(1); vector<int> worst(2,0); double avg[2]={0,0}; int cnt=0;
  while(T.read(cin)){ cnt++; int n=T.n; int ks[2][2]={{(n+1)/2,2*((n+1)/2)},{n,n+1}};
    for(int r=0;r<2;r++){ int k=ks[r][0],K=ks[r][1]; vector<vector<int>> F,G; long long seen=0;
      Enum E(T,k); E.cb=[&](const vector<int>&f){ seen++; if(F.size()<200)F.push_back(f); else { long long j=rng()%seen; if(j<200)F[j]=f; } return true;}; E.run();
      Enum H(T,K); H.cb=[&](const vector<int>&g){ G.push_back(g); return G.size()<400000;}; H.run();
      // include both colourings via x->m-x handled by fixed colour
      int w=0; double s=0; for(auto&f:F){ int best=99; for(auto&g:G){ int d=0; for(int i=0;i<n&&d<best;i++){ int a=g[i]; if(r==0) a%=k; d+= a!=f[i]; } if(d<best){best=d; if(!d)break;} } w=max(w,best); s+=best; }
      worst[r]=max(worst[r],w); avg[r]+=s/F.size(); } }
  printf("trees %d | k->2k worst %d mean %.2f | k=n->n+1 worst %d mean %.2f\n",cnt,worst[0],avg[0]/cnt,worst[1],avg[1]/cnt); }
