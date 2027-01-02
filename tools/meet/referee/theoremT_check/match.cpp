// Referee A, Theorem T. Given the numbering of the rest in coordinates, can the leaves of piles
// at 0, P, U be filled in?  Numbers and lengths 1..M, a leaf at g with number x has length |x-g|.
// Min cost: q 0, p 1, u 1000, so the answer also says how few leaves p and u are forced to have.
#include <vector>
#include <deque>
#include <cstdlib>
#include <cstdio>
extern "C" int solve(int M,int ng,const int*g,const int*cost,int nun,const int*un,int nul,const int*ul,int*count,int*outlen,int*outpile){
  std::vector<char> fn(M+1,1),fl(M+1,1); fn[0]=fl[0]=0;
  for(int i=0;i<nun;i++){ if(un[i]<1||un[i]>M||!fn[un[i]]) return -1; fn[un[i]]=0; }
  for(int i=0;i<nul;i++){ if(ul[i]<1||ul[i]>M||!fl[ul[i]]) return -2; fl[ul[i]]=0; }
  std::vector<int> mn(M+1,0),ml(M+1,0),mg(M+1,-1); // number->length, length->number, pile of number
  std::vector<int> freeN;
  for(int x=1;x<=M;x++) if(fn[x]){ if(fl[x]){mn[x]=x;ml[x]=x;mg[x]=0;} else freeN.push_back(x); }
  std::vector<long> d(M+1); std::vector<int> par(M+1),pg(M+1); std::vector<char> in(M+1);
  for(size_t s=0;s<freeN.size();s++){
    std::fill(d.begin(),d.end(),1L<<60); std::deque<int> Q;
    for(size_t t=s;t<freeN.size();t++){int x=freeN[t]; d[x]=0; par[x]=0; Q.push_back(x); in[x]=1;}
    long best=1L<<60; int bx=0,bl=0,bg=0;
    while(!Q.empty()){ int x=Q.front(); Q.pop_front(); in[x]=0;
      for(int k=0;k<ng;k++){ int L=std::abs(x-g[k]); if(L<1||L>M||!fl[L]) continue; if(mn[x]==L) continue;
        long nd=d[x]+cost[k];
        if(!ml[L]){ if(nd<best){best=nd;bx=x;bl=L;bg=k;} }
        else { int y=ml[L]; long dd=nd-cost[mg[y]];
          if(dd<d[y]){ d[y]=dd; par[y]=x; pg[y]=k; if(!in[y]){in[y]=1; if(!Q.empty()&&dd<d[Q.front()]) Q.push_front(y); else Q.push_back(y);} } } } }
    if(!bl){ if(getenv("DBG")){ printf("numbers left:"); for(size_t t=s;t<freeN.size()&&t<s+20;t++) printf(" %d",freeN[t]);
      printf("\nlengths left:"); int c=0; for(int y=1;y<=M&&c<20;y++) if(fl[y]&&!ml[y]) {printf(" %d",y);c++;} printf("\n"); }
      return (int)(freeN.size()-s); }   // numbers left without a length
    int x=bx,L=bl,k=bg;
    while(true){ int old=mn[x]; mn[x]=L; ml[L]=x; mg[x]=k; if(!par[x]) break; int px=par[x]; L=old; k=pg[x]; x=px; }
    for(size_t t=s;t<freeN.size();t++) if(freeN[t]==x){ freeN[t]=freeN[s]; freeN[s]=x; break; }
  }
  for(int k=0;k<ng;k++) count[k]=0;
  for(int x=1;x<=M;x++) if(mn[x]) count[mg[x]]++;
  if(outlen) for(int x=0;x<=M;x++){ outlen[x]=mn[x]; outpile[x]=mn[x]?mg[x]:-1; }
  return 0;
}
