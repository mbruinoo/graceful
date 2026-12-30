// The matching lemma, as written: elements are aggregated (copies of one element are alike),
// pairs are built one at a time along a shortest augmenting path through OPEN patterns only.
#include <vector>
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <cmath>
struct Group {
  int k; std::vector<int> d; std::vector<int> subT, addT;
  Group(std::vector<int> d_) : k(1), d(d_) {
    for (int x : d) k *= x;
    subT.resize((size_t)k*k); addT.resize((size_t)k*k);
    for (int a=0;a<k;a++) for (int b=0;b<k;b++) {
      int s=0,t=0,m=1,p=a,q=b;
      for (int f : d) { s += ((p%f - q%f + f)%f)*m; t += ((p%f+q%f)%f)*m; p/=f; q/=f; m*=f; }
      subT[(size_t)a*k+b]=s; addT[(size_t)a*k+b]=t;
    }
  }
  int sub(int a,int b) const { return subT[(size_t)a*k+b]; }
  int add(int a,int b) const { return addT[(size_t)a*k+b]; }
  int neg(int a) const { return sub(0,a); }
};
static int lambdaOf(long long M,int k){ int e=0; long double p=1; while(p<(long double)M*k){p*=5;e++;} return 2*e+4; }
struct MatchResult { bool ok; long long pairs; int maxJoins; long long longPaths; };
// returns P[y*k+l] = number of pairs (y,l); used[z]
static MatchResult matchPairs(const Group&G, std::vector<long long> a, std::vector<long long> b,
    const std::vector<long long>&w, const std::vector<long long>&c, long long lambda,
    std::vector<long long>&P, std::vector<long long>&used) {
  int k=G.k; P.assign((size_t)k*k,0); used.assign(k,0);
  MatchResult R{true,0,0,0};
  long long d=0; for(long long x:a) d+=x;
  std::vector<int> fromL(k), fromY(k), queue;
  auto open=[&](int z){ return w[z]>0 && used[z] <= c[z]-lambda; };
  while (R.pairs<d) {
    int y0=-1; for(int y=0;y<k;y++) if(a[y]>0){y0=y;break;}
    // BFS: y -> l by an open join, l -> y' by an existing pair. a,b hold the FREE copies.
    std::fill(fromL.begin(),fromL.end(),-1); std::fill(fromY.begin(),fromY.end(),-1);
    fromY[y0]=k; queue.assign(1,y0); int end=-1;
    for(size_t h=0; h<queue.size() && end<0; h++){
      int y=queue[h];
      for(int l=0;l<k;l++){
        if(fromL[l]>=0 || !open(G.sub(y,l))) continue;
        fromL[l]=y;
        if(b[l]>0){end=l;break;}
        for(int y2=0;y2<k;y2++) if(P[(size_t)y2*k+l]>0 && fromY[y2]<0){fromY[y2]=l;queue.push_back(y2);}
      }
    }
    if(end<0){R.ok=false;return R;}
    int joins=0, l=end;
    while(true){
      int y=fromL[l]; joins++;
      int z=G.sub(y,l); P[(size_t)y*k+l]++; used[z]++;
      if(fromY[y]==k) break;
      int l2=fromY[y]; P[(size_t)y*k+l2]--; used[G.sub(y,l2)]--; l=l2;
    }
    a[y0]--; b[end]--; R.pairs++;
    if(joins>R.maxJoins)R.maxJoins=joins;
    if(joins>1)R.longPaths++;
    if(joins>lambda){R.ok=false;return R;}
    for(int z=0;z<k;z++) if(used[z]>c[z]){R.ok=false;return R;}
  }
  return R;
}
