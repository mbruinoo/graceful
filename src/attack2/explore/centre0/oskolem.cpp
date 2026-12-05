// oskolem J [maxsol] [hooked]: oriented Skolem sequences of order J (see skolem.py). Counts up to maxsol.
#include <bits/stdc++.h>
static int getenv_int(){ const char*e=getenv("PRINT"); return e?atoi(e):3; }
using namespace std;
int J,N; long long maxsol=1,nsol=0,nodes=0; vector<int> cell,A,O; vector<char> usedv;
bool rec(int i){ nodes++;
  if(i==0){ nsol++; if(nsol<=(long long)getenv_int()){ for(int k=1;k<=J;k++) printf("%d:(%d,%d)%c ",k,A[k],A[k]+k,O[k]?'U':'L'); printf("\n"); } return nsol>=maxsol; }
  for(int a=1;a+i<=N;a++){ int b=a+i; if(cell[a]||cell[b]) continue;
    for(int o=0;o<2;o++){ int v=o?b+i:b; if(v<J+1||v>2*J||usedv[v]) continue;
      cell[a]=cell[b]=i; usedv[v]=1; A[i]=a; O[i]=o; if(rec(i-1)) return true; cell[a]=cell[b]=0; usedv[v]=0; } }
  return false; }
int main(int c,char**v){ J=atoi(v[1]); if(c>2) maxsol=atoll(v[2]); N=2*J; cell.assign(N+2,0); A.assign(J+1,0); O.assign(J+1,0); usedv.assign(2*J+1,0);
  rec(J); printf("J=%d found=%lld (cap %lld) nodes=%lld\n",J,nsol,maxsol,nodes); }
