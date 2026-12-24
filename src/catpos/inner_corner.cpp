// Corner sum: which exact pairs (first on p, last on q) exist, by min(p+q, depth sum). corner TABLES n0 n1 kmin
#include "tab.h"
int main(int c,char**v){ Tables T; T.load(v[1]); int kmin=atoi(v[4]); for(int n=atoi(v[2]);n<=atoi(v[3]);n++){ map<int,array<long,3>> r; vector<W> ws; gen(n,ws); int pr=0;
#pragma omp parallel for schedule(dynamic,4)
 for(size_t i=0;i<ws.size();i++){W w=ws[i];int S[2];w.sides(S);int F=S[0],G=S[(w.L-1)&1];bool same=w.L&1;Srch s; for(int p=0;p<F;p++)for(int q=0;q<G;q++){ if(same&&p==q)continue; if(excluded(w,p,q))continue; int k=min(p+q,F+G-2-p-q); if(k<kmin||T.has(w,p,q)||p+q>F+G-2-p-q)continue;
  int res=-1; for(int t=0;t<60&&res<0;t++) res=s.run(w,p,q,t<50?3000:300000,true,t+7); if(res==1&&!verify(w,s.a,p,q)){puts("BAD");exit(1);}
#pragma omp critical
  { r[k][res+1]++; if(res<1&&k>=5&&pr++<12) printf("  %s %s p%d q%d F%d G%d\n",res?"open":"NONE",w.str().c_str(),p,q,F,G);} } }
 printf("n %d (k: open/none/found)",n); for(auto&k:r) printf(" %d:%ld/%ld/%ld",k.first,k.second[0],k.second[1],k.second[2]); puts(""); fflush(stdout);} }
