// Second program, written separately from depth_sets.py: depth sets of every vertex of the paths P_2..P_N.
// Method differs from the Python one: it builds the labelling edge by edge from the LONGEST difference down.
// In an alpha-labelling with low labels 0..a-1 and high labels a..n-1, the edge with difference d joins
// low label x to high label x+d.  We place differences n-1, n-2, ..., 1 as pairs (x, x+d) and keep only the
// sets of pairs that form one path; then read off, for each vertex of the path, its position.
// Output format is the same as depth_sets.py.   g++ -O2 -o depth_sets depth_sets.cpp && ./depth_sets 20
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;
int n, a;                       // labels 0..a-1 are low
int deg[32], nb[32][2];         // graph on labels
int comp[32];                   // union-find over labels
long long cnt;
vector<set<int>> D;
int find(int x){ while(comp[x]!=x) x=comp[x]; return x; }
void record(){
  // the label graph is a path on n labels; walk it from an end
  int s=-1; for(int x=0;x<n;x++) if(deg[x]==1){ s=x; break; }
  int order[32], prev=-1, cur=s;
  for(int i=0;i<n;i++){ order[i]=cur; int nx=(nb[cur][0]!=prev)?nb[cur][0]:nb[cur][1];
    if(deg[cur]==1) nx=(i==0)?nb[cur][0]:-1; prev=cur; cur=nx; }
  for(int dir=0;dir<2;dir++){           // the path can be read in both directions: two labellings
    cnt++;
    for(int i=0;i<n;i++){ int lab=order[dir?n-1-i:i]; D[i].insert(lab<a?lab:n-1-lab); }
  }
}
void place(int d){
  if(d==0){ record(); return; }
  for(int x=0;x<a;x++){ int y=x+d; if(y<a||y>=n) continue;
    if(deg[x]==2||deg[y]==2) continue;
    int rx=find(x), ry=find(y); if(rx==ry) continue;     // would close a cycle
    nb[x][deg[x]++]=y; nb[y][deg[y]++]=x; comp[rx]=ry;
    place(d-1);
    comp[rx]=rx; deg[x]--; deg[y]--;
  }
}
set<int> missPrinted(int n,int v){ set<int> m;
  if(n>=5&&n%4==1&&(v==0||v==n-1)) m.insert((n-1)/4);
  if(n==5&&v==2) m.insert(0);
  if(n==6&&(v==1||v==4)) m.insert(1);
  return m; }
set<int> missCorrected(int n,int v){ set<int> m=missPrinted(n,v);
  if(n==5&&v==2) m.insert(2);
  if(n==9&&v==4){ m.insert(1); m.insert(3); }
  return m; }
int main(int argc,char**argv){
  int N=argc>1?atoi(argv[1]):20, badP=0, badC=0;
  printf("n v class_size alpha_labellings depth_set printed corrected\n");
  for(n=2;n<=N;n++){
    D.assign(n,set<int>()); cnt=0;
    // low class is the even places (size ceil(n/2)) or the odd places (size floor(n/2))
    for(int t=0;t<2;t++){ a=t==0?(n+1)/2:n/2; if(t==1&&n%2==0) break;   // equal sizes: one value of a covers both
      for(int x=0;x<n;x++){ deg[x]=0; comp[x]=x; }
      place(n-1); }
    for(int v=0;v<n;v++){ int f=(v%2==0)?(n+1)/2:n/2; set<int> full,p,c;
      for(int i=0;i<f;i++){ full.insert(i); }
      p=full; for(int x:missPrinted(n,v)) p.erase(x);
      c=full; for(int x:missCorrected(n,v)) c.erase(x);
      bool okp=(D[v]==p), okc=(D[v]==c); badP+=!okp; badC+=!okc;
      printf("%d %d %d %lld {",n,v,f,cnt); bool first=true;
      for(int x:D[v]){ printf(first?"%d":",%d",x); first=false; }
      printf("} %s %s\n",okp?"ok":"DIFFERS",okc?"ok":"DIFFERS"); }
    fflush(stdout);
  }
  printf("# paths P_2..P_%d: vertices where the printed theorem differs: %d; where the corrected one differs: %d\n",N,badP,badC);
}
