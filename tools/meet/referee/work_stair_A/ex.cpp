// every graceful line on slots 0..N whose brackets > lam form a staircase, lam = floor((N+4)/3), taken to the star (full=1) or one round (full=0)
#include "line.h"
int N,lam,full,lit; long long lines=0,bad=0,maxj=0,tot=0,cross=0; Line x; mt19937 rng(7);
int root(V&u,int a){while(u[a]!=a)a=u[a];return a;}
int part=0,parts=1; void leaf(){ if(lines++%parts!=part) return; Line y=x; long long j0=JUMPS; try{ NEED(y.tree(),"start"); int l=lam; while(l>1&&y.stair(l-1)) l--; // l = longest bracket out of place
    if(full){ for(l=lam;l>=1;l--){ Round r(y,l,lit,&rng); NEED(r.run(),"no side"); } tostar(y);} else { Round r(y,lam,lit,0); NEED(r.run(),"no side"); } }
  catch(Bad&b){ if(!bad++){ printf("BAD %s :",b.why); for(int k=N;k;k--)printf(" %d~%d",x.p[k],x.p[k]+k); puts(""); } }
  long long d=JUMPS-j0; tot+=d; maxj=max(maxj,d); }
void rec(int k,V u,bool all){ if(!k){ if(all){ bool ok=false; for(int l=0;3*l<=N+4;l++) ok|=x.stair(l); cross+=ok; } else leaf(); return; }
  int lo=0,hi=N-k; if(!all&&k>lam&&k<N){lo=x.p[k+1];hi=lo+1;}
  for(int q=lo;q<=hi;q++){ int a=root(u,q),b=root(u,q+k); if(a==b)continue; V w=u; w[a]=b; x.p[k]=q; rec(k-1,w,all);} }
int main(int c,char**v){ N=atoi(v[1]); full=atoi(v[2]); lit=atoi(v[3]); if(c>5){part=atoi(v[4]);parts=atoi(v[5]);} lam=min(N,(N+4)/3); x.N=N; x.p.assign(N+1,0); V u(N+1); for(int i=0;i<=N;i++)u[i]=i;
  rec(N,u,false); if(N<=10) rec(N,u,true); if(parts>1)printf("part %d/%d ",part,parts); printf("N=%d nodes=%d lam=%d lines=%lld bad=%lld jumps total=%lld max=%lld",N,N+1,lam,lines,bad,tot,maxj); if(N<=10)printf(" crosscount=%lld",cross); puts(""); }
