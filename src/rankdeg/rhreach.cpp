// Downward swing closure.  Start from the realisations of the threshold sequences (sorted b with no sorted graphical
// up-neighbour).  Repeatedly apply single swings i -> j (i<j) whose result is again sorted (covers only if coveronly).
// Report: sorted b reached, sorted b missed, realisations reached / total, and examples of unreached realisations.
//   ./rhreach M [coveronly]
#include <bits/stdc++.h>
using namespace std;
int M; typedef vector<int> V; map<V, vector<V>> R;
V deg(const V& t){V b(M,0);for(int d=1;d<M;d++)for(int k=0;k<t[d];k++){b[k]++;b[k+d]++;}return b;}
bool srt(const V& b){for(int k=0;k+1<M;k++)if(b[k]<b[k+1])return false;return true;}
void rec(V& t,int d){if(d==M){V b=deg(t);if(srt(b))R[b].push_back(t);return;}for(int x=0;x<=M-d;x++){t[d]=x;rec(t,d+1);}}
bool eg(V s){sort(s.rbegin(),s.rend());long sum=0;for(int x:s)sum+=x;if(sum%2)return false;int n=s.size();for(int k=1;k<=n;k++){long L=0,Rr=(long)k*(k-1);for(int a=0;a<k;a++)L+=s[a];for(int a=k;a<n;a++)Rr+=min(s[a],k);if(L>Rr)return false;}return true;}
string S(const V&v,int f=0){string s;for(size_t k=f;k<v.size();k++){s+=to_string(v[k]);if(k+1<v.size())s+=",";}return s;}
int main(int argc,char**argv){M=atoi(argv[1]);int cov=argc>2?atoi(argv[2]):0;V t(M,0);rec(t,1);
  set<V> seen; deque<V> q; long total=0;
  for(auto&[b,T]:R){ total+=T.size(); bool up=false;
    for(int i=0;i<M&&!up;i++)for(int j=i+1;j<M&&!up;j++){V c=b;c[i]++;c[j]--;if(c[j]>=0&&srt(c)&&eg(c))up=true;}
    if(!up) for(auto&x:T){seen.insert(x);q.push_back(x);} }
  while(!q.empty()){V x=q.front();q.pop_front();V c=deg(x);
    for(int i=0;i<M;i++)for(int j=i+1;j<M;j++){V b=c;b[i]--;b[j]++;if(b[i]<0||!srt(b))continue; if(cov&&!(j==i+1||c[i]==c[j]+2))continue;
      for(int w=0;w<M;w++){if(w==i||w==j)continue;int e=abs(i-w),d=abs(j-w);if(d==e)continue;
        if(x[e]==min(i,w)+1&&x[d]==min(j,w)){V u=x;u[e]--;u[d]++;if(!seen.count(u)){seen.insert(u);q.push_back(u);}}}}}
  long bmiss=0; vector<string> ex; long reachedB=0;
  for(auto&[b,T]:R){bool any=false;for(auto&x:T)if(seen.count(x))any=true; if(any)reachedB++; else {bmiss++; if(ex.size()<5)ex.push_back(S(b));}}
  printf("M=%d %s: sorted b %zu, reached %ld, missed %ld; realisations reached %zu of %ld\n",M,cov?"covers":"all transfers",R.size(),reachedB,bmiss,seen.size(),total);
  for(auto&s:ex)printf("   missed b=%s\n",s.c_str());
  long frozen=0, frozenUnreached=0; set<V> thrB;
  for(auto&[b,T]:R){ bool up=false; for(int i=0;i<M&&!up;i++)for(int j=i+1;j<M&&!up;j++){V c=b;c[i]++;c[j]--;if(c[j]>=0&&srt(c)&&eg(c))up=true;}
    if(!up) continue;
    for(auto&x:T){ int ups=0; for(int i=0;i<M&&!ups;i++)for(int j=i+1;j<M&&!ups;j++){V c=b;c[i]++;c[j]--;if(c[j]<0||!srt(c))continue;
      for(int w=0;w<M;w++){if(w==i||w==j)continue;int e=abs(j-w),d=abs(i-w);if(d==e)continue;if(x[e]==min(j,w)+1&&x[d]==min(i,w))ups++;}}
      if(!ups){frozen++; if(!seen.count(x))frozenUnreached++;} } }
  if(!cov) printf("   non-threshold realisations with no upward sorted swing (frozen): %ld, of which unreached: %ld\n",frozen,frozenUnreached);
  int shown=0; for(auto&[b,T]:R)for(auto&x:T)if(!seen.count(x)&&shown<6&&!cov){shown++;
    // does x have an upward sorted swing (j -> i, i<j)?
    int ups=0; for(int i=0;i<M;i++)for(int j=i+1;j<M;j++){V c=b;c[i]++;c[j]--;if(c[j]<0||!srt(c))continue;
      for(int w=0;w<M;w++){if(w==i||w==j)continue;int e=abs(j-w),d=abs(i-w);if(d==e)continue;if(x[e]==min(j,w)+1&&x[d]==min(i,w))ups++;}}
    printf("   unreached realisation b=%s t=%s  (upward sorted swings: %d, realisations of b: %zu)\n",S(b).c_str(),S(x,1).c_str(),ups,T.size());}
}
