// D for every vertex of every path to 17 vertices; prints those not full. Labelling = sequence of positions along the path.
#include <bits/stdc++.h>
using namespace std;int n;unsigned D[32];int p[32];
void rec(int i,unsigned ua,unsigned ub,unsigned s){if(i==n){for(int k=0;k<n;k++)D[k]|=1u<<p[k];return;}
 int f=i&1?n/2:(n+1)/2;unsigned&u=i&1?ub:ua;for(int x=0;x<f;x++)if(!(u>>x&1)&&(i==0||!(s>>(x+p[i-1])&1))){p[i]=x;unsigned o=u;u|=1u<<x;rec(i+1,ua,ub,i?s|1u<<(x+p[i-1]):s);u=o;}}
int main(){for(n=1;n<=17;n++){memset(D,0,sizeof D);rec(0,0,0,0);for(int k=0;2*k<n;k++){int f=k&1?n/2:(n+1)/2;if(D[k]!=(1u<<f)-1){printf("path %d vertex %d missing",n,k+1);for(int x=0;x<f;x++)if(!(D[k]>>x&1))printf(" %d",x);puts("");}}fflush(stdout);}}
