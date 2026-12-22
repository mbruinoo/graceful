// random lines: outer staircase random, inner tree by a long random walk of legal jumps from a random word (or a random fill); all the way to the star
#include "line.h"
int main(int c,char**v){ int n=atoi(v[1]),cnt=atoi(v[2]),lit=atoi(v[3]),ext=atoi(v[4]),seed=atoi(v[5]); int N=n-1; mt19937 rng(seed); long long bad=0,mx=0; int lmax=0; long long r2=0;
  for(int it=0;it<cnt;it++){ Line x; x.N=N; x.p.assign(N+1,0); int lam=(N+4)/3; int L=0,R=0;
    if(ext){ do{ lam=(N+4)/3+1+rng()%(N/2-(N+4)/3); L=1+rng()%(N-lam); R=N+1-lam-L; }while(max(L,R)<lam-1); }
    else { L=1+rng()%(N-lam); if(it%3==0) L=(N+1-lam)/2+it%2; R=N+1-lam-L; }
    // L-1 of the N-lam-1 steps go left
    V d(N-lam-1,0); for(int i=0;i<L-1;i++)d[i]=1; shuffle(d.begin(),d.end(),rng); for(int k=N-1;k>lam;k--) x.p[k]=x.p[k+1]+d[N-1-k];
    for(int k=1;k<=lam;k++) x.p[k]=L; // star at the inner slot 0
    vector<char> in; int W=40*lam; for(int s=0;s<W;s++){ int g=1+rng()%lam; x.branch(g,0,in); V q; for(int a=0;a+g<=N;a++) if(in[a]!=in[a+g]) q.push_back(a); x.p[g]=q[rng()%q.size()]; }
    long long j0=JUMPS; try{ NEED(x.tree()&&x.stair(lam),"start"); for(int l=lam;l>=1;l--){ Round r(x,l,lit,it%4==0?&rng:0); NEED(r.run(),"no side"); } tostar(x);}catch(Bad&b){ if(!bad++) printf("BAD %s\n",b.why);} 
    mx=max(mx,JUMPS-j0); lmax=max(lmax,lam); }
  printf("nodes=%d lines=%d lam<=%d bad=%lld jumps=%lld max per line=%lld literal=%d ext=%d\n",n,cnt,lmax,bad,JUMPS,mx,lit,ext); }
