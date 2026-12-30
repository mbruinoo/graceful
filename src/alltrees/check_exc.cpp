// Second, separate exhaustive search (no random restarts, no group automorphisms).
// Inner nodes are numbered first, then leaves; leaves at one node get non-decreasing numbers.
// stdin: lines "n p1 ... p(n-1)"; prints NO (no A-cordial labelling) or YES.
#include <cstdio>
#include <vector>
#include <cstdlib>
using namespace std;
int k,n,q,r,q2,r2,nover,eover; int T[64][64],vc[64],ec[64];
vector<int> ord,up,lab,prevleaf;
bool two;            // all factors 2: basis change lets a new independent number be the next power of 2
bool go(int i,int sp){
  if(i==n) return true;
  int v=ord[i];
  int lo = prevleaf[v]>=0 ? lab[prevleaf[v]] : 0;
  int hi = i==0 ? 1 : k;              // translation: the first node gets 0
  for(int x=lo;x<hi;x++){
    if(two && x>sp) break;
    if(vc[x]>q || (vc[x]==q && nover==r)) continue;
    int y=-1; if(i){ y=T[x][lab[up[v]]]; if(ec[y]>q2 || (ec[y]==q2 && eover==r2)) continue; }
    bool a=vc[x]==q, b=i && ec[y]==q2;
    lab[v]=x; vc[x]++; nover+=a; if(i){ ec[y]++; eover+=b; }
    bool ok=go(i+1, two&&x==sp ? 2*sp : sp);
    vc[x]--; nover-=a; if(i){ ec[y]--; eover-=b; }
    if(ok) return true;
  }
  return false;
}
int main(int argc,char**argv){
  vector<int> m; k=1; two=true; for(int i=1;i<argc;i++){ m.push_back(atoi(argv[i])); k*=m.back(); if(m.back()!=2) two=false; }
  for(int a=0;a<k;a++) for(int b=0;b<k;b++){ int x=a,y=b,z=0,s=1; for(int d:m){ z+=(x%d+y%d)%d*s; x/=d; y/=d; s*=d; } T[a][b]=z; }
  while(scanf("%d",&n)==1){
    vector<vector<int>> adj(n); for(int i=1;i<n;i++){ int p; if(scanf("%d",&p)!=1) return 1; adj[i].push_back(p); adj[p].push_back(i); }
    int root=0; while(adj[root].size()<2 && root+1<n) root++;
    // inner nodes in depth-first order, then the leaves
    ord.clear(); up.assign(n,-1); vector<int> st{root}, leaves;
    while(!st.empty()){ int v=st.back(); st.pop_back(); if(v!=root && adj[v].size()==1){ leaves.push_back(v); continue; } ord.push_back(v);
      for(int w:adj[v]) if(w!=up[v]){ up[w]=v; st.push_back(w); } }
    prevleaf.assign(n,-1); vector<int> last(n,-1); for(int v:leaves){ prevleaf[v]=last[up[v]]; last[up[v]]=v; ord.push_back(v); }
    q=n/k; r=n%k; q2=(n-1)/k; r2=(n-1)%k; nover=eover=0; for(int i=0;i<64;i++) vc[i]=ec[i]=0; lab.assign(n,0);
    puts(go(0,1)?"YES":"NO"); fflush(stdout);
  }
}
