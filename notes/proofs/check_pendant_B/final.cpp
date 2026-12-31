// final check: sees only the edge list (int32 pairs of numbers).  Tests: N edges; numbers 0..N all used; differences 1..N
// once each; one threshold with a smaller and a larger end on every edge; connected.  Writes the tree with its
// nodes of degree 2 removed: lines "a b length".
#include <cstdio>
#include <vector>
#include <numeric>
#include <algorithm>
using namespace std;
int main(int c,char**v){FILE*f=fopen(v[1],"rb");vector<int>e;fseek(f,0,2);long n=ftell(f)/4;rewind(f);e.resize(n);if(fread(e.data(),4,n,f)!=(size_t)n)return 1;
 int N=n/2;vector<char>len(N+1,0);vector<int>d(N+1,0),p(N+1);iota(p.begin(),p.end(),0);int lo=-1,hi=N+1,comp=N+1;
 auto fd=[&](int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;};
 for(int i=0;i<N;i++){int a=e[2*i],b=e[2*i+1];if(a>b)swap(a,b);if(a<0||b>N||a==b||len[b-a]){puts("BAD length");return 1;}len[b-a]=1;d[a]++;d[b]++;lo=max(lo,a);hi=min(hi,b);a=fd(a);b=fd(b);if(a!=b){p[a]=b;comp--;}}
 for(int i=0;i<=N;i++)if(!d[i]){puts("BAD number unused");return 1;}
 if(lo>=hi){puts("BAD not alpha");return 1;} if(comp!=1){puts("BAD not connected");return 1;}
 vector<int>s(N+2,0),a(2*(size_t)N);for(int i=0;i<=N;i++)s[i+1]=s[i]+d[i];vector<int>q(s.begin(),s.end()-1);
 for(int i=0;i<N;i++){int x=e[2*i],y=e[2*i+1];a[q[x]++]=y;a[q[y]++]=x;}
 for(int i=0;i<=N;i++)if(d[i]!=2)for(int j=s[i];j<s[i+1];j++){int pr=i,x=a[j],l=1;while(d[x]==2){int y=a[s[x]]==pr?a[s[x]+1]:a[s[x]];pr=x;x=y;l++;}if(i<x||(i==x))printf("%d %d %d\n",i,x,l);}
 fprintf(stderr,"alpha ok, N=%d\n",N);}
