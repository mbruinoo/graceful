// Finds a labelling of a tree with one node on a chosen number, by randomised depth-first search with restarts.
// Input, one request per line:  mode n k  v1 L1 ... vk Lk  a1 b1 a2 b2 ... (k >= 1 chosen nodes, then n-1 edges, nodes 0..n-1)
//   mode 1: alpha-labelling in which the side of v1 is the low side (numbers 0..s-1), each vi on the number Li
//   mode 0: any graceful labelling with each vi on Li (Li = -1: free)
// Output: the n numbers, or "none" (no labelling found within the limit; NOT a proof that there is none).
// Edges are placed longest first. Nothing here is trusted: join.py tests every labelling from the definition.
#include <bits/stdc++.h>
using namespace std;
int n,v,mode; vector<int> want,owner; vector<vector<int>> g; vector<int> sd,lab,at; int s; mt19937 rng(1); long bud;
bool okLab(int x,int l){ if(want[x]>=0&&l!=want[x])return false; if(at[l]>=0)return false; if(owner[l]>=0&&owner[l]!=x)return false;
  if(mode==1) return sd[x]==sd[v]? l<s : l>=s; return true; }
bool rec(int len){
  if(!len) return true; if(--bud<0) return false;
  struct M{int x,lx,y,ly;}; vector<M> m;
  for(int a=0;a+len<n;a++){ int b=a+len,x=at[a],y=at[b];
    if(x>=0&&y>=0) continue;                       // both placed: an edge between them would already be used
    if(x>=0||y>=0){ int p=x>=0?x:y,l=x>=0?b:a; for(int q:g[p]) if(lab[q]<0&&okLab(q,l)) m.push_back({q,l,-1,0}); }
    else for(int p=0;p<n;p++) if(lab[p]<0&&okLab(p,a)) for(int q:g[p]) if(lab[q]<0&&okLab(q,b)) m.push_back({p,a,q,b}); }
  // the edge between two placed nodes is counted the moment the second one is placed; used[] keeps the lengths distinct
  shuffle(m.begin(),m.end(),rng);
  stable_sort(m.begin(),m.end(),[](const M&p,const M&q){return (p.y<0)>(q.y<0);});
  extern vector<char> used;
  for(auto&k:m){ vector<int> u; bool good=true; auto put=[&](int x,int l){ lab[x]=l; at[l]=x; for(int q:g[x]) if(lab[q]>=0){ int d=abs(l-lab[q]); if(used[d]) good=false; else {used[d]=1;u.push_back(d);} } };
    put(k.x,k.lx); if(good&&k.y>=0) put(k.y,k.ly);
    if(good){ int t=len; while(t&&used[t])t--; if(rec(t)) return true; }
    for(int d:u) used[d]=0; at[k.lx]=-1; lab[k.x]=-1; if(k.y>=0&&lab[k.y]>=0){at[k.ly]=-1;lab[k.y]=-1;}
    if(bud<0) return false; }
  return false; }
vector<char> used;
int main(int c,char**a){ long lim=c>1?atol(a[1]):20000; int tries=c>2?atoi(a[2]):300; string line;
  while(getline(cin,line)){ stringstream f(line); int k; f>>mode>>n>>k; want.assign(n,-1); owner.assign(n,-1); for(int i=0,x,l;i<k;i++){f>>x>>l; if(!i)v=x; want[x]=l; if(l>=0)owner[l]=x;} g.assign(n,{}); for(int i=0,x,y;i<n-1;i++){f>>x>>y;g[x].push_back(y);g[y].push_back(x);}
    sd.assign(n,-1); sd[0]=0; vector<int> q{0}; for(size_t i=0;i<q.size();i++) for(int y:g[q[i]]) if(sd[y]<0){sd[y]=1-sd[q[i]];q.push_back(y);}
    s=0; for(int x=0;x<n;x++) s+=sd[x]==sd[v]; bool ok=false;
    for(int t=0;t<tries&&!ok;t++){ lab.assign(n,-1); at.assign(n,-1); used.assign(n+1,0); bud=lim; ok=n==1||rec(n-1); if(!ok&&bud>=0) break; }
    if(n==1) lab[0]=0;
    if(!ok) puts("none"); else { for(int x=0;x<n;x++) printf("%d ",lab[x]); puts(""); } fflush(stdout); } }
