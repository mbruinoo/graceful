// D(a,b), m=a+b+2 edges: w joined to c1 (a leaves), c2 (b leaves). For every (a,b) the set of numbers w takes. Plain search over all c1,c2,w and all ways to
// give the remaining numbers to the two stars, longest missing length first. No symmetry used.
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std; int m,w,x,y; vector<vector<char>> hit; 
static bool any; static vector<char> done_;
void rec(unsigned long numL,unsigned long len,int a){ if(!numL){ int b=m-2-a; if(a>0&&b>0) hit[a][w]=1; return; }
  int l=63-__builtin_clzl(len); int c[4][2]={{x-l,0},{x+l,0},{y-l,1},{y+l,1}};
  for(auto&q:c) if(q[0]>=0&&q[0]<=m&&(numL>>q[0]&1)) rec(numL&~(1ul<<q[0]),len&~(1ul<<l),a+!q[1]); }
int main(int c,char**v){ for(m=atoi(v[1]);m<=atoi(v[2]);m++){ hit.assign(m,vector<char>(m+1,0));
  for(w=0;w<=m;w++)for(x=0;x<=m;x++)for(y=0;y<=m;y++) if(w!=x&&w!=y&&x!=y&&abs(w-x)!=abs(w-y)) rec(((1ul<<(m+1))-1)&~(1ul<<w|1ul<<x|1ul<<y),((1ul<<(m+1))-2)&~(1ul<<abs(w-x)|1ul<<abs(w-y)),0);
  printf("n=%d:",m+1); int worst=0; for(int a=(m-1)/2;a<=m-3;a++){ int d=0; while(d<=m&&!hit[a][d]) d++; if(d) printf(" (%d,%d)->%d",a,m-2-a,d); if(d>worst)worst=d; } printf("  worst %d\n",worst); fflush(stdout);} }
