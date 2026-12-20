// Upward form.  For every sorted realised b that is not threshold: is there an up-neighbour c = b + e_i - e_j
// (i<j, c sorted and realised) such that from EVERY realisation of c a one-defect swing walk (see rhdefect.cpp)
// of length <= cap reaches a realisation of b?  If yes for all b, induction down from the threshold sequences
// needs only "c is realised", with no choice of realisation.   ./rhup M [cap] [coveronly]
#include <bits/stdc++.h>
using namespace std;
int M; typedef vector<int> V;
map<V, vector<V>> R;
V deg(const V& t){V b(M,0);for(int d=1;d<M;d++)for(int k=0;k<t[d];k++){b[k]++;b[k+d]++;}return b;}
bool srt(const V& b){for(int k=0;k+1<M;k++)if(b[k]<b[k+1])return false;return true;}
void rec(V& t,int d){if(d==M){V b=deg(t);if(srt(b))R[b].push_back(t);return;}for(int x=0;x<=M-d;x++){t[d]=x;rec(t,d+1);}}
int CAP;
bool onedef(const V& g,const V& b){int pos=0,neg=0;for(int k=0;k<M;k++){int x=g[k]-b[k];if(x>0)pos+=x;else neg-=x;}return pos<=1&&neg<=1;}
int walk(const V& t0,const V& b){
  map<V,int> dist; deque<V> q; dist[t0]=0; q.push_back(t0);
  while(!q.empty()){ V t=q.front(); q.pop_front(); int dd=dist[t]; if(dd>=CAP) continue;
    for(int e=1;e<M;e++){ if(t[e]==0) continue; for(int d=1;d<M;d++){ if(d==e||t[d]==M-d) continue;
      V u=t; u[e]--; u[d]++; if(dist.count(u)) continue; V g=deg(u); if(!onedef(g,b)) continue;
      dist[u]=dd+1; if(g==b) return dd+1; q.push_back(u);} } }
  return 99;
}
int main(int argc,char**argv){
  M=atoi(argv[1]); CAP=argc>2?atoi(argv[2]):8; int coveronly=argc>3?atoi(argv[3]):0;
  V t(M,0); rec(t,1);
  long nonthr=0, good=0, good1=0; vector<string> bad;
  for(auto&[b,Tb]:R){
    bool hasup=false, ok=false, ok1=false;
    for(int i=0;i<M;i++) for(int j=i+1;j<M;j++){
      V c=b; c[i]++; c[j]--; if(c[j]<0||!srt(c)||!R.count(c)) continue;
      bool cover=(j==i+1)||c[i]==c[j]+2; if(coveronly&&!cover) continue;
      hasup=true; if(ok1) continue;
      int mx; if(getenv("ANY")){mx=99; for(auto&tt:R[c]) mx=min(mx,walk(tt,b));} else {mx=0; for(auto&tt:R[c]){mx=max(mx,walk(tt,b)); if(mx==99)break;}}
      if(mx<99) ok=true; if(mx==1) ok1=true;
    }
    if(!hasup) continue; nonthr++; if(ok) good++; if(ok1) good1++;
    if(!ok && bad.size()<8){string s; for(int x:b) s+=to_string(x)+","; bad.push_back(s);}
  }
  const char* q=getenv("ANY")?"SOME":"EVERY";
  printf("M=%d %s: non-threshold sorted b %ld; with an up-neighbour reached from %s realisation (walk <= %d) %ld; by one swing %ld\n",M,coveronly?"cover up-neighbours":"all up-neighbours",nonthr,q,CAP,good,good1);
  for(auto&s:bad) printf("   fails: b=%s\n",s.c_str());
}
