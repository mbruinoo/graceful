// One pile of k leaves at p, a small rest H (rooted at p, no leaf child), v on 0.
// p is on x = t or m-t.  H must satisfy, for every length l:
//   #{u in H-p : |f(u)-x| = l} - #{edges of H of length l} = [l<=t] - [l>m-t].
// The pile then takes all unused numbers (verify.py rebuilds the whole tree).
// usage: [SKIP=file] [FRAC=Q] scan MODE kmin kmax [W [cap]] < rests      MODE = first | all | count | list
//   W>0: only numbers within W of 0 or of m.  cap: stop after that many search steps.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <set>
using std::vector;
static int r, vi, m, x, t, par[16], prv[16], rem_[16], f[16], l1;
static vector<int> vals;
static int diff[4096], ecnt[4096];
static char used[4096];
static long long steps, cap, nsol;
static bool stopAtFirst;
static vector<vector<int>> sols; static bool keep;
static inline void bump(int l,int s){ l1-=abs(diff[l]); diff[l]+=s; l1+=abs(diff[l]); }
static bool dfs(int i){
  if(i>r){ if(l1) return false; nsol++; if(keep){ vector<int> s; s.push_back(x); for(int j=1;j<=r;j++)s.push_back(f[j]); sols.push_back(s);} return stopAtFirst; }
  int P=par[i];
  int n=(i==vi)?1:(int)vals.size();
  for(int c=0;c<n;c++){
    int val=(i==vi)?0:vals[c];
    if(i!=vi && used[val]) continue;
    if(prv[i] && val<=f[prv[i]]) continue;
    int e=abs(val-f[P]); if(ecnt[e]) continue;
    int d=abs(val-x);
    if(cap && ++steps>cap) return true;
    bump(d,1); bump(e,-1);
    if(l1<=2*rem_[i]){
      f[i]=val; used[val]=1; ecnt[e]=1;
      bool st=dfs(i+1);
      ecnt[e]=0; if(i!=vi) used[val]=0;
      if(st){ bump(d,-1); bump(e,1); return true; }
    }
    bump(d,-1); bump(e,1);
  }
  return false;
}
int main(int argc,char**argv){
  std::string mode=argv[1]; int kmin=atoi(argv[2]), kmax=atoi(argv[3]);
  int W=argc>4?atoi(argv[4]):0; cap=argc>5?atoll(argv[5]):0;
  stopAtFirst = (mode=="first"); keep=(mode=="list");
  int id;
  std::set<std::pair<int,int>> skip; // env SKIP=file of "id k": pairs already proved to fail
  if(const char*sf=getenv("SKIP")){ FILE*F=fopen(sf,"r"); if(!F) return 1; int a,b; while(fscanf(F,"%d %d",&a,&b)==2) skip.insert({a,b}); fclose(F); }
  while(scanf("%d %d %d",&id,&r,&vi)==3){
    for(int i=1;i<=r;i++) if(scanf("%d",&par[i])!=1) return 1;
    for(int i=1;i<=r;i++) if(scanf("%d",&prv[i])!=1) return 1;
    rem_[r]=0; for(int i=r;i>=1;i--) rem_[i-1]=rem_[i]+(par[i]!=0);
    int depth2=rem_[0];
    for(int k=kmin;k<=kmax;k++){
      if(skip.count({id,k})) continue;
      m=r+k;
      vals.clear();
      int Q=getenv("FRAC")?atoi(getenv("FRAC")):1; // env FRAC=Q: numbers within W of j*m/q, q<=Q
      for(int a=0;2*a<=m;a++){ // from both ends inwards
        if(W){ bool near=false; for(int q=1;q<=Q&&!near;q++){ int j=(2*a*q+m)/(2*m); near=abs(a*q-j*m)<=W*q; } if(!near) continue; }
        vals.push_back(a); if(m-a!=a) vals.push_back(m-a);
      }
      long long total=0; bool found=false, capped=false;
      int tmax = vi==0?0:(depth2<m/2?depth2:m/2);
      for(t=0;t<=tmax && !(found&&stopAtFirst);t++) for(int side=0;side<2;side++){
        if(vi==0){ if(side) break; x=0; } else { x= side? t : m-t; if(x==0) continue; if(side && x==m-t) continue; }
        memset(diff,0,sizeof(int)*(m+1)); memset(ecnt,0,sizeof(int)*(m+1)); memset(used,0,m+1);
        l1=0; for(int l=1;l<=t;l++){bump(l,-1); bump(m+1-l,1);}
        if(l1>2*depth2) continue;
        f[0]=x; used[x]=1; if(vi>0){ if(x==0) continue; used[0]=1; }
        nsol=0; sols.clear(); steps=0;
        bool st=dfs(1);
        if(cap && steps>cap) capped=true;
        if(nsol) found=true;
        total+=nsol;
        if(mode=="count" && nsol) printf("T %d %d %d %d %lld\n",id,k,t,x,nsol);
        if(mode=="list") for(auto&s:sols){ printf("S %d %d %d",id,k,t); for(int q:s)printf(" %d",q); printf("\n"); }
        if(stopAtFirst&&found){ printf("R %d %d found %d",id,k,x); for(int j=1;j<=r;j++)printf(" %d",f[j]); printf("\n"); break; }
      }
      if(mode=="first"){ if(!found) printf("R %d %d %s\n",id,k,capped?"limit":"none"); }
      else if(mode=="count") printf("C %d %d %lld\n",id,k,total);
      fflush(stdout);
    }
  }
}
