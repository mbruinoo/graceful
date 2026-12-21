// throatP.cpp (referee path_B, job 2): ./throatP N   every graceful tree line M on N dots with a leaf y put into a throat beside w (w not on slot 0); L = M - y.
// Classes T N B A (0..3) as in end_A.md §1. Tests: converse of the survival rule, pairs true in L iff true in M, class of a pair kept, rest of L buildable iff rest of M buildable,
// and the par condition of referee A (sufficient) and of referee B (iff), for each class.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef long long ll;
static int n; static vector<pair<int,int>> E; static V nb; static unordered_map<int,bool> G; static unordered_map<int,bool> BB[4];
static int len(int S,pair<int,int>x){return __builtin_popcount(S>>x.first&((1<<(x.second-x.first))-1));}
static bool grace(int S){auto it=G.find(S);if(it!=G.end())return it->second;unsigned L=0;bool ok=true;for(auto&x:E)if((S>>x.first&1)&&(S>>x.second&1)){int d=len(S,x);if(L>>d&1)ok=false;L|=1u<<d;}return G[S]=ok;}
static V leaves(int S){V r;for(int x=1;x<n;x++)if((S>>x&1)&&__builtin_popcount(nb[x]&S)==1)r.push_back(x);return r;}   // slot 0 is v and stays
// class of the pair p,q as last move of S (rest graceful assumed): 0 single-splittable, 1 near-miss, 2 one band, 3 any
static int lenAt(int S,int x){for(auto&e:E)if((e.first==x||e.second==x)&&(S>>e.first&1)&&(S>>e.second&1))return len(S,e);return -1;}
static int kind(int S,int p,int q){int best=3;if(grace(S&~(1<<p))||grace(S&~(1<<q)))return 0;for(int t=0;t<2;t++,swap(p,q)){int H=S&~(1<<q);int m=__builtin_popcount(H);V c(m,0);for(auto&e:E)if((H>>e.first&1)&&(H>>e.second&1))c[len(H,e)]++;
   int two=0,D=0,M=0,z=0;bool big=false;for(int d=1;d<m;d++){if(c[d]==2)two++,D=d;if(c[d]==0)z++,M=d;if(c[d]>2)big=true;}if(big||two!=1||z!=1)continue;best=min(best,2);if(M==D+1&&lenAt(H,p)==D&&lenAt(S,q)==D+2)best=min(best,1);}return best;}
static bool build(int S,int X){int k=__builtin_popcount(S);if(k==2)return true;auto it=BB[X].find(S);if(it!=BB[X].end())return it->second;bool r=false;V l=leaves(S);
  for(int x:l)if(!r&&grace(S&~(1<<x))&&build(S&~(1<<x),X))r=true;
  if(X&&k>3)for(size_t i=0;i<l.size()&&!r;i++)for(size_t j=0;j<i&&!r;j++){int P=S&~(1<<l[i])&~(1<<l[j]);if(grace(P)&&kind(S,l[i],l[j])<=X&&build(P,X))r=true;}
  return BB[X][S]=r;}
static int last(int S,int X){int r=0;V l=leaves(S);for(int x:l)if(grace(S&~(1<<x))&&build(S&~(1<<x),X))r|=1<<x;      // set of leaves that peel last, alone or in a true pair
  if(X&&__builtin_popcount(S)>3)for(size_t i=0;i<l.size();i++)for(size_t j=0;j<i;j++){int P=S&~(1<<l[i])&~(1<<l[j]);if(grace(P)){int k=kind(S,l[i],l[j]);if(k&&k<=X&&build(P,X))r|=1<<l[i]|1<<l[j];}}return r;}
static bool par(int S,int La){int lf=0;for(int x:leaves(S))lf|=1<<x;for(int u=1;u<n;u++)if((S>>u&1)&&(nb[u]&lf)&&!(nb[u]&La))return false;return true;}
static ll st=0,sg=0,pa=0,bad[6],pu[4],cA[4],lost[4],bA[4],bB[4],dif[4];
static void line(){int full=(1<<n)-1;for(int y=1;y<n;y++)if(__builtin_popcount(nb[y])==1){int w=__builtin_ctz(nb[y]);if(abs(w-y)!=1||w==0)continue;bool th=true;for(auto&e:E)if(e.first!=y&&e.second!=y&&!(e.first<y&&y<e.second))th=false;if(!th)continue;
   G.clear();for(auto&b:BB)b.clear();st++;int L=full&~(1<<y);if(!grace(L)||!grace(full))bad[0]++;V l=leaves(L);
   for(int x:l)if(x!=w){sg++;if(grace(L&~(1<<x))!=grace(full&~(1<<x)))bad[1]++;else if(grace(L&~(1<<x)))for(int X=0;X<4;X++)if(build(L&~(1<<x),X)!=build(full&~(1<<x),X))bad[2]++;}
     else if(!grace(L&~(1<<x)))bad[1]++;
   for(size_t i=0;i<l.size();i++)for(size_t j=0;j<i;j++)if(l[i]!=w&&l[j]!=w&&n>4){int Q=1<<l[i]|1<<l[j];bool a=grace(L&~Q),b=grace(full&~Q);if(a!=b)bad[3]++;else if(a){int k=kind(L,l[i],l[j]);pa+=k>0;if(k!=kind(full,l[i],l[j]))bad[4]++;for(int X=0;X<4;X++)if(build(L&~Q,X)!=build(full&~Q,X))bad[5]++;}}
   for(int X=0;X<4;X++){if(build(L,X)!=build(full,X))bad[2]++;if(!build(L,X))continue;int a=last(L,X);if(!par(L,a))continue;pu[X]++;bool res=par(full,last(full,X));lost[X]+=!res;
     int lf=0;for(int x:l)lf|=1<<x;
     bool A=true;if(lf>>w&1){int x=__builtin_ctz(nb[w]&L);if(x!=0&&(nb[x]&lf&~(1<<w)))A=(nb[x]&a&~(1<<w))!=0;}                                       // referee A
     bool Bc=true;for(int u=1;u<n;u++)if((L>>u&1)&&(nb[u]&lf&~(1<<w))&&!(nb[u]&a&~(1<<w)))Bc=false;                                                  // referee B
     cA[X]+=A;if(A!=res)bA[X]++;if(Bc!=res)bB[X]++;if(A!=Bc)dif[X]++;}}}
static void rec(int d,array<signed char,16>c){if(!d){nb.assign(n,0);for(auto&e:E)nb[e.first]|=1<<e.second,nb[e.second]|=1<<e.first;line();return;}
  for(int i=0;i+d<n;i++){int x=c[i],y=c[i+d];if(x==y)continue;auto k=c;for(int t=0;t<n;t++)if(k[t]==x)k[t]=y;E.push_back({i,i+d});rec(d-1,k);E.pop_back();}}
int main(int c,char**v){n=atoi(v[1]);array<signed char,16>k;for(int i=0;i<16;i++)k[i]=i;rec(n-1,k);
  printf("N %d throat steps %lld singles %lld true pairs %lld | bad: graceful %lld, single iff %lld, single buildable iff %lld, pair iff %lld, pair class %lld, pair buildable iff %lld\n",n,st,sg,pa,bad[0],bad[1],bad[2],bad[3],bad[4],bad[5]);
  for(int X=0;X<4;X++)printf("   class %c par steps %lld condition holds %lld lost %lld | condition A wrong %lld, B wrong %lld, A differs from B %lld\n","TNBA"[X],pu[X],cA[X],lost[X],bA[X],bB[X],dif[X]);}
