// Positions every node of a path can take in an alpha-labelling, by walking along the path.  ./paths 18  (seconds)
#include <cstdio>
#include <cstdlib>
int n,x[32];unsigned D[32],u[2],s;int sz[2];
void go(int i){if(i==n){for(int v=0;v<n;v++)D[v]|=1u<<x[v];return;}int k=i&1;for(int q=0;q<sz[k];q++){if(u[k]>>q&1)continue;int t=i?q+x[i-1]:31;if(i&&(t>n-2||s>>t&1))continue;u[k]|=1u<<q;if(i)s|=1u<<t;x[i]=q;go(i+1);u[k]&=~(1u<<q);if(i)s&=~(1u<<t);}}
int main(int c,char**v){for(n=1;n<=atoi(v[1]);n++){sz[0]=(n+1)/2;sz[1]=n/2;for(int i=0;i<n;i++)D[i]=0;go(0);
  for(int i=0;i<n;i++)if(D[i]!=(1u<<sz[i&1])-1){printf("%d nodes, node %d (from 0) misses position",n,i);for(int q=0;q<sz[i&1];q++)if(!(D[i]>>q&1))printf(" %d",q);puts("");}}printf("all others up to %d nodes are full\n",n-1);}
