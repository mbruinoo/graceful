// Referee A, Theorem T: exact search, three stars on rests with 3..5 nodes, v a non-leaf gets 0.
// All rests (trees on 3,4,5 nodes), three pile nodes containing all leaves of the rest, piles >= 2, N <= 24.
#include <cstdio>
#include <vector>
#include <cstdlib>
#include <set>
#include <map>
#include <algorithm>
using namespace std;
static int N,R; static vector<pair<int,int>> E; static int lab[8],cnt[3],pn[3];
static long steps;
static bool fill(unsigned long long freeX,unsigned long long freeY){
  if(!freeY) return true;
  int L=63-__builtin_clzll(freeY);
  for(int i=0;i<3;i++){ if(!cnt[i]) continue; int g=lab[pn[i]];
    for(int s=-1;s<=1;s+=2){ int x=g+s*L; if(x<0||x>N||!(freeX>>x&1)) continue;
      cnt[i]--; bool ok=fill(freeX&~(1ULL<<x),freeY&~(1ULL<<L)); cnt[i]++; if(ok) return true; } }
  return false;
}
static int order[8],par[8];
static bool rec(int k,unsigned long long usedX,unsigned long long usedY){
  if(k==R){ unsigned long long all=(1ULL<<(N+1))-1; return fill(all&~usedX,(all&~1ULL)&~usedY); }
  int u=order[k];
  for(int x=0;x<=N;x++){ if(usedX>>x&1) continue; int L=abs(x-lab[par[u]]); if(usedY>>L&1) continue;
    lab[u]=x; if(rec(k+1,usedX|1ULL<<x,usedY|1ULL<<L)) return true; }
  return false;
}
int main(){
  vector<pair<const char*,vector<pair<int,int>>>> trees={
   {"P3",{{0,1},{1,2}}},{"P4",{{0,1},{1,2},{2,3}}},{"S3",{{0,1},{0,2},{0,3}}},
   {"P5",{{0,1},{1,2},{2,3},{3,4}}},{"fork5",{{0,1},{1,2},{2,3},{2,4}}},{"S4",{{0,1},{0,2},{0,3},{0,4}}}};
  long total=0,bad=0;
  for(auto&tr:trees){ E=tr.second; R=E.size()+1; vector<int>deg(R,0); for(auto&e:E){deg[e.first]++;deg[e.second]++;}
    map<int,int> fails;
    for(int a=0;a<R;a++)for(int b=a+1;b<R;b++)for(int c=b+1;c<R;c++){ pn[0]=a;pn[1]=b;pn[2]=c;
      bool ok=true; for(int i=0;i<R;i++) if(deg[i]==1&&i!=a&&i!=b&&i!=c) ok=false; if(!ok) continue;
      for(int v=0;v<R;v++){ bool isp=(v==a||v==b||v==c); if(deg[v]<2 && !isp) continue;
        // order from v
        order[0]=v; par[v]=v; vector<char>seen(R,0); seen[v]=1; int h=0,t=1;
        while(h<t){int x=order[h++]; for(auto&e:E){int y=-1; if(e.first==x)y=e.second; if(e.second==x)y=e.first; if(y>=0&&!seen[y]){seen[y]=1;par[y]=x;order[t++]=y;}}}
        for(int p1=2;p1<=20;p1++)for(int p2=2;p2<=20;p2++)for(int p3=2;p3<=20;p3++){
          N=R-1+p1+p2+p3; if(N>24) continue;
          cnt[0]=p1;cnt[1]=p2;cnt[2]=p3; lab[v]=0; total++;
          if(!rec(1,1ULL,0)){ bad++; int m=min(p1,min(p2,p3)); fails[m]++;
             if(m>=3) printf("FAIL %s piles at %d,%d,%d sizes %d,%d,%d v=%d N=%d\n",tr.first,a,b,c,p1,p2,p3,v,N); }
          cnt[0]=p1;cnt[1]=p2;cnt[2]=p3;
        }
      }
    }
    printf("%s done; failures by smallest pile:",tr.first); for(auto&f:fails) printf(" %d:%d",f.first,f.second); printf(" (cases so far %ld, failing %ld)\n",total,bad); fflush(stdout);
  }
}
