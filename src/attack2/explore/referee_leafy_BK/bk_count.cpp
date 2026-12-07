// Referee BK: count graceful labellings of trees with m edges (all tree placements).
#include <bits/stdc++.h>
int m, par[32]; long long cnt;
int f(int x){ while(par[x]!=x) x=par[x]; return x; }
void rec(int d){ if(!d){cnt++;return;} for(int a=0;a+d<=m;a++){int ra=f(a),rb=f(a+d); if(ra==rb) continue; par[ra]=rb; rec(d-1); par[ra]=ra;} }
int main(int c,char**v){ for(int n=2;n<=atoi(v[1]);n++){ m=n-1; cnt=0; for(int i=0;i<=m;i++)par[i]=i; rec(m); printf("n=%d placements %lld\n",n,cnt);} }
