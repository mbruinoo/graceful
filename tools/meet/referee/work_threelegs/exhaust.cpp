// own exhaustive searches on a spider.  mode A: alpha in places, centre on place 0 (edge sums 0..n-2).
// mode G: graceful with centre label c (edge differences n-1..1).  argv: mode legs...   stdin-free.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstring>
using namespace std;
int n; vector<pair<int,int>> E; vector<int> col, lab; vector<char> done; bool used[2][64]; int cnt[2]; long long nodes;
bool A(int s){ if(s==n-1) return true; nodes++;
  for(size_t e=0;e<E.size();e++){ if(done[e]) continue; int u=E[e].first,v=E[e].second; if(col[u]) swap(u,v);
    int lo,hi; lo=0; hi=s; if(lab[u]>=0) lo=hi=lab[u]; if(lab[v]>=0){int p=s-lab[v]; if(p<lo||p>hi) continue; lo=hi=p;}
    for(int p=lo;p<=hi;p++){ int q=s-p; if(p<0||p>=cnt[0]||q<0||q>=cnt[1]) continue;
      bool nu=lab[u]<0, nv=lab[v]<0; if(nu&&used[0][p]) continue; if(nv&&used[1][q]) continue;
      if(nu){lab[u]=p;used[0][p]=1;} if(nv){lab[v]=q;used[1][q]=1;} done[e]=1;
      if(A(s+1)) return true; done[e]=0; if(nu){lab[u]=-1;used[0][p]=0;} if(nv){lab[v]=-1;used[1][q]=0;} } }
  return false; }
bool G(int d){ if(d==0) return true; nodes++;
  for(size_t e=0;e<E.size();e++){ if(done[e]) continue; int u=E[e].first,v=E[e].second;
    for(int dir=0;dir<2;dir++){ int lo=0,hi=n-1-d; // lab[u]=p, lab[v]=p+d
      if(lab[u]>=0){ if(lab[u]>hi){swap(u,v);continue;} lo=hi=lab[u]; }
      if(lab[v]>=0){ int p=lab[v]-d; if(p<lo||p>hi){swap(u,v);continue;} lo=hi=p; }
      for(int p=lo;p<=hi;p++){ int q=p+d; bool nu=lab[u]<0,nv=lab[v]<0; if(nu&&used[0][p]) continue; if(nv&&used[0][q]) continue;
        if(nu){lab[u]=p;used[0][p]=1;} if(nv){lab[v]=q;used[0][q]=1;} done[e]=1;
        if(G(d-1)) return true; done[e]=0; if(nu){lab[u]=-1;used[0][p]=0;} if(nv){lab[v]=-1;used[0][q]=0;} }
      swap(u,v); } }
  return false; }
int main(int argc,char**argv){ char mode=argv[1][0]; col={0};
  for(int i=2;i<argc;i++){ int L=atoi(argv[i]); int prev=0; for(int d=1;d<=L;d++){int v=col.size(); col.push_back(d%2); E.push_back({prev,v}); prev=v;} }
  n=col.size(); lab.assign(n,-1); done.assign(E.size(),0); for(int c:col) cnt[c]++;
  lab[0]=0; used[0][0]=1; bool ok= mode=='A'?A(0):G(n-1);
  if(!ok){printf("NONE\n");return 0;} for(int x:lab) printf("%d ",x); printf("\n"); }
