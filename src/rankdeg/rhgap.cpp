// Adjacent transfers i -> i+1 split by the gap g = c_i - c_{i+1} (>= 2 for b sorted).  For each g: number of
// (c, i) with no swing from ANY realisation, and with no swing from SOME realisation.   ./rhgap M
#include <bits/stdc++.h>
using namespace std;
int M; typedef vector<int> V; map<V, vector<V>> R;
V deg(const V& t){V b(M,0);for(int d=1;d<M;d++)for(int k=0;k<t[d];k++){b[k]++;b[k+d]++;}return b;}
bool srt(const V& b){for(int k=0;k+1<M;k++)if(b[k]<b[k+1])return false;return true;}
void rec(V& t,int d){if(d==M){V b=deg(t);if(srt(b))R[b].push_back(t);return;}for(int x=0;x<=M-d;x++){t[d]=x;rec(t,d+1);}}
bool swing(const V& t,int i,int j){for(int w=0;w<M;w++){if(w==i||w==j)continue;int e=abs(i-w),d=abs(j-w);if(d==e)continue;if(t[e]==min(i,w)+1&&t[d]==min(j,w))return true;}return false;}
int main(int argc,char**argv){M=atoi(argv[1]);V t(M,0);rec(t,1);
  map<int,array<long,3>> h; map<int,string> ex;
  for(auto&[c,T]:R)for(int i=0;i+1<M;i++){int g=c[i]-c[i+1]; if(g<2)continue; V b=c;b[i]--;b[i+1]++; if(!srt(b))continue;
    int good=0; for(auto&x:T) good+=swing(x,i,i+1);
    auto&a=h[g]; a[0]++; if(good==0)a[1]++; if(good<(int)T.size()){a[2]++; if(!ex.count(g)){string s;for(int x:c)s+=to_string(x)+",";ex[g]=s+" i="+to_string(i);}}}
  for(auto&[g,a]:h)printf("M=%d gap %d: transfers %ld, no swing from any realisation %ld, some realisation without a swing %ld %s\n",M,g,a[0],a[1],a[2],ex.count(g)?("e.g. c="+ex[g]).c_str():"");
}
