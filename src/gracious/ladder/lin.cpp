// k=2: is every failure to lift to 4 explained by the four parity equations mod 2?  usage: lin < trees
#include "lab.h"
int main(){ Tree T; long long tot=0,fail=0,lin=0,linOK=0; map<int,long long> pat; 
  while(T.read(cin)){ int n=T.n,m=T.m; int N[4]={0},L[4]={0}; for(int x=0;x<=m;x++)N[x%4]++; for(int x=1;x<=m;x++)L[x%4]++;
    Enum E(T,2); E.cb=[&](const vector<int>&f){ tot++;
      // equations: bit i of row = coefficient of node i; rhs in bit 63
      uint64_t r[4]={0,0,0,0}; int beta=0; for(int i=0;i<n;i++) r[f[i]]^=1ULL<<i;
      for(int i=1;i<n;i++){ int p=T.par[i]; uint64_t b=(1ULL<<i)|(1ULL<<p); if(f[i]==f[p]) r[2]^=b; else { r[3]^=b; int up=T.col[i]?i:p; if(f[up]==0) beta++; } }
      int rhs[4]={N[2]&1,N[3]&1,L[2]&1,(L[3]+beta)&1}; int mask=0;
      for(int s=1;s<16;s++){ uint64_t a=0; int b=0; for(int t=0;t<4;t++) if(s>>t&1){a^=r[t]; b^=rhs[t];} if(!a && b) mask|=1<<s; }
      bool ok=false; Enum H(T,4); for(int i=0;i<n;i++)H.al[i]=5ULL<<f[i]; H.cb=[&](const vector<int>&){ok=true;return false;}; H.run();
      if(!ok){ fail++; if(mask) lin++; pat[mask]++; } else if(mask) linOK++; return true; };
    E.run(); }
  printf("labellings %lld nolift %lld explained %lld contradiction %lld patterns:",tot,fail,lin,linOK); for(auto&[k,v]:pat){ printf(" [");for(int s=1;s<16;s++) if(k>>s&1) printf("%s%s%s%s+",s&1?"z":"",s&2?"o":"",s&4?"e":"",s&8?"d":""); printf("]:%lld",v);} puts(""); }
