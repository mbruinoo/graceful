// lines.cpp : per-tree enumeration of every line with a gap (alpha-labelling) of one rooted branch,
// and for each line the list of "moves" (decompositions) it admits.  Reads lines "name" (nested brackets,
// root outermost) from stdin.  Output per branch: name f, then for each slot t (0..f-1) the OR of the move bits
// over all lines with the root on t, and the number of such lines (capped).
// Places: side 0 = nodes at even depth (the root's side, f of them), side 1 = odd depth (g).  An edge between
// places i (side 0) and j (side 1) has sum i+j; a line uses every sum 0..n-2 once.
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
typedef unsigned long long u64;
int n,f,g; vector<int> par,side,dep; vector<vector<int>> ad; vector<int> idx; // idx: place index on own side
int pos[64]; int rowN[2][64]; bool used[128]; int esum[64]; // esum[v] for edge v-par[v]
long long CAP; int DUMP=0; u64 loff[64]; long long cnt[64]; u64 feat[64];
vector<string> FN={"Rleaf","Rroot","R","D","Dleaf","Lroot","Lkid","L","G","Pend"};
enum{RLEAF=1,RROOT=2,RR=4,DD=8,DLEAF=16,LROOT=32,LKID=64,LL=128,GG=256,PEND=512};
int T=-1; // required root slot, or -1
void classify(){
  int t=pos[0]; if(cnt[t]>=CAP) {cnt[t]++;return;} cnt[t]++;
  u64 F=0; int ei[64],ej[64],ev[64]; // by sum
  for(int v=1;v<n;v++){int a=v,b=par[v];int i=side[a]==0?pos[a]:pos[b],j=side[a]==0?pos[b]:pos[a];int s=i+j;ei[s]=i;ej[s]=j;ev[s]=v;}
  // cuts
  int R[64],C[64];{int r=1<<20,c=1<<20;for(int s=n-2;s>=0;s--){r=min(r,ei[s]);c=min(c,ej[s]);R[s]=r;C[s]=c;}}
  {int r=0,c=0;for(int a=2;a<=n-1;a++){r=max(r,ei[a-2]+1);c=max(c,ej[a-2]+1);
      bool ok = (r+c==a) && (a==n-1 || (R[a]==r && C[a]==c));
      if(!ok) continue;
      // connecting edge has sum a-1 ; outer piece has a nodes, inner n-a
      int v=ev[a-1]; int outer=a, inner=n-a; // edge v - par[v]
      bool rootEdge = (par[v]==0);
      if(inner==1){ int lone = (r==f-1&&c==g)? rowN[0][f-1] : rowN[1][g-1]; F|= lone==0? RROOT : (par[lone]==0? RLEAF : DLEAF); }
      else if(rootEdge) F|=RR; else F|=DD;
    }
    // a=1: outer piece single node at (0,0)? piece of 1 node: sums 1..n-2 must avoid row 0 or col 0
  }
  {// a single-node outer piece: the node at row 0 (or column 0) has only the edge of sum 0
    int r0=0,c0=0;for(int s=1;s<=n-2;s++){if(ei[s]==0)r0++;if(ej[s]==0)c0++;}
    for(int k=0;k<2;k++){ if((k==0?r0:c0)!=0) continue; int lone=rowN[k][0]; F|= lone==0? RROOT : (par[lone]==0? RLEAF : DLEAF); }
  }
  // leaves coming off alone (anywhere)
  for(int l=0;l<n;l++){ if(ad[l].size()!=1) continue; int u=ad[l][0]; int e = (l==0)? u : l; int sl=esum[e]; int k=pos[l], X=side[l];
    bool ok=true; for(int v=1;v<n&&ok;v++){ if(v==e) continue; int a=v,b=par[v]; int xe = side[a]==X? pos[a]:pos[b]; int s=esum[v]; if((s>sl)!=(xe>k)) ok=false; }
    if(ok){ if(l==0) F|=LROOT; else if(par[l]==0) F|=LKID; else F|=LL; loff[t]|=1ull<<l; } }
  // legs: leaf l, its neighbour m of degree 2
  for(int l=0;l<n;l++){ if(ad[l].size()!=1) continue; int m=ad[l][0]; if(ad[m].size()!=2) continue; int k=pos[l], j=pos[m], X=side[l];
    bool seen[128]={0}; bool ok=true; for(int v=1;v<n&&ok;v++){ int a=v,b=par[v]; if(a==l||b==l||a==m&&b==l) continue; if((a==m&&b==l)||(b==m&&a==l)) continue;
      if(a==m||b==m){ /* edge m-u removed too */ continue; }
      int pa = pos[a]-((side[a]==X && pos[a]>k)||(side[a]!=X && pos[a]>j)); int pb=pos[b]-((side[b]==X && pos[b]>k)||(side[b]!=X && pos[b]>j)); int s=pa+pb; if(seen[s]) ok=false; seen[s]=1; }
    if(ok) F|=GG; }
  feat[t]|=F;
  if(DUMP){printf("L");for(int v=0;v<n;v++)printf(" %d",pos[v]);printf(" F %llx\n",F);}
}
// search
void place(int u,int p){pos[u]=p;rowN[side[u]][p]=u;for(int w:ad[u])if(pos[w]>=0){int e=(par[w]==u)?w:u;int s=pos[u]+pos[w];used[s]=1;esum[e]=s;}}
void unplace(int u){for(int w:ad[u])if(pos[w]>=0){used[pos[u]+pos[w]]=0;}rowN[side[u]][pos[u]]=-1;pos[u]=-1;}
bool canplace(int u,int p){ if(rowN[side[u]][p]>=0) return false; if(u==0&&T>=0&&p!=T) return false; bool loc[128]={0};
  for(int w:ad[u])if(pos[w]>=0){int s=p+pos[w];if(used[s]||loc[s])return false;loc[s]=1;} return true;}
int order[128]; long long nodes;
void rec(int k){
  if(k==n-1){classify();return;}
  int s=order[k]; if(used[s]){rec(k+1);return;}
  nodes++;
  for(int i=max(0,s-g+1);i<=min(f-1,s);i++){int j=s-i;int x=rowN[0][i],y=rowN[1][j];
    if(x>=0&&y>=0)continue;
    if(x>=0||y>=0){int a=x>=0?x:y,p=x>=0?j:i; int leafdone=0;
      for(int w:ad[a])if(pos[w]<0){ if(ad[w].size()==1 && w!=0){ if(leafdone) continue; leafdone=1; }
        if(canplace(w,p)){place(w,p); if(used[s]) rec(k+1); unplace(w);} } }
    else { for(int v=1;v<n;v++){int a=v,b=par[v]; if(pos[a]>=0||pos[b]>=0)continue; int u0=side[a]==0?a:b,u1=side[a]==0?b:a;
        // twin leaves: skip leaf a if an earlier sibling leaf of b is also unplaced
        if(ad[a].size()==1){bool tw=false;for(int w:ad[b]) if(w<a && w!=par[b] && ad[w].size()==1 && pos[w]<0 && par[w]==b) {tw=true;break;} if(tw)continue;}
        if(!canplace(u0,i))continue; place(u0,i); if(canplace(u1,j)){place(u1,j); rec(k+1); unplace(u1);} unplace(u0);} }
  }
}
int main(int argc,char**argv){ CAP = argc>1? atoll(argv[1]) : (1LL<<60); DUMP=getenv("DUMP")!=0; char buf[4096];
  while(scanf("%s",buf)==1){ string nm=buf; int tt=-1; if(scanf("%d",&tt)!=1) tt=-1; // optional: second token slot
    // parse
    par.clear();side.clear();ad.clear();dep.clear(); vector<int> st; n=0;
    for(char ch:nm){ if(ch=='('){ int v=n++; par.push_back(st.empty()?-1:st.back()); dep.push_back(st.size()); st.push_back(v);} else st.pop_back(); }
    ad.assign(n,{}); for(int v=1;v<n;v++){ad[v].push_back(par[v]);ad[par[v]].push_back(v);}
    side.resize(n); f=g=0; for(int v=0;v<n;v++){side[v]=dep[v]&1; if(side[v]) g++; else f++;}
    for(int v=0;v<n;v++)pos[v]=-1; memset(rowN,-1,sizeof rowN); memset(used,0,sizeof used); for(int i=0;i<64;i++){cnt[i]=0;feat[i]=0;loff[i]=0;}
    for(int k=0;k<n-1;k++) order[k]= (k&1)? n-2-k/2 : k/2;
    T=tt; nodes=0;
    if(n==1){printf("%s 1 0:1:0\n",nm.c_str());continue;}
    rec(0);
    printf("%s %d",nm.c_str(),f); for(int t=0;t<f;t++) printf(" %d:%lld:%llx:%llx",t,cnt[t],feat[t],loff[t]); printf(" nodes=%lld\n",nodes); fflush(stdout);
  }
}
