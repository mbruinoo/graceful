// exact: graceful labelling of rest + b leaves at p (node 0) with 0 on v. stdin: lines of gen.py.
// usage: exact bmin bmax [nodecap]  prints the b with no labelling (F) and the b left undecided (?)
// Used fact: p's number P lies within s-1 of an end; for every d, the used numbers other than P at
// distance d from P, minus [d is a tree length], must equal (1 if d<=min(P,N-P) else 0).
#include <bits/stdc++.h>
using namespace std;
int s,N,P,m0,sumabs,L; long long nodes,cap; vector<int> ord_,pa,f; int E[512],usedn[512],D[512];
static inline void chg(int d,int delta){sumabs-=abs(D[d]); D[d]+=delta; sumabs+=abs(D[d]);}
bool rec(int i){
  int rem=(int)ord_.size()-i;
  if(sumabs>2*rem) return false;
  if(rem==0) return sumabs==0;
  if(++nodes>cap) return false;
  int x=ord_[i], y=pa[x];
  bool isp = (x==0);
  for(int t=0;t<=(isp?0:N);t++){
    int val=isp?P:((t&1)?N-t/2:t/2);
    if(usedn[val]) continue;
    if(!isp && val==P) continue;
    int l=abs(val-f[y]); if(E[l]) continue;
    usedn[val]=1;E[l]=1;f[x]=val;
    if(!isp) chg(abs(val-P),1); chg(l,-1);
    bool r=rec(i+1);
    chg(l,1); if(!isp) chg(abs(val-P),-1);
    usedn[val]=0;E[l]=0;
    if(r) return true;
    if(nodes>cap) return false;
  }
  return false;
}
int main(int argc,char**argv){
  int bmin=atoi(argv[1]), bmax=atoi(argv[2]); cap=argc>3?atoll(argv[3]):3000000LL;
  int v;
  while(cin>>s>>v){
    vector<int> par(s,-1); for(int i=1;i<s;i++) cin>>par[i];
    vector<vector<int>> adj(s); for(int i=1;i<s;i++){adj[i].push_back(par[i]);adj[par[i]].push_back(i);}
    vector<int> path; for(int x=v;x!=-1;x=par[x]) path.push_back(x);
    pa.assign(s,-1); vector<int> seen(s,0); seen[v]=1; ord_.clear();
    for(size_t k=1;k<path.size();k++){ord_.push_back(path[k]); pa[path[k]]=path[k-1]; seen[path[k]]=1;}
    vector<int> q={v}; for(int x:ord_) q.push_back(x);
    for(size_t h=0;h<q.size();h++){int x=q[h]; for(int y:adj[x]) if(!seen[y]){seen[y]=1;pa[y]=x;q.push_back(y);ord_.push_back(y);}}
    string fails,und;
    for(int b=bmin;b<=bmax;b++){
      N=s-1+b; bool ok=false, capped=false;
      for(P=1;P<=N && !ok;P++){
        if(min(P,N-P)>s-1) continue;
        m0=min(P,N-P);
        memset(E,0,sizeof E);memset(usedn,0,sizeof usedn);memset(D,0,sizeof D);
        sumabs=0; for(int d=1;d<=m0;d++){D[d]=-1;sumabs++;} for(int d=max(P,N-P)+1;d<=N;d++){D[d]=1;sumabs++;}
        f.assign(s,-1); f[v]=0; usedn[0]=1; chg(P,1); nodes=0;
        ok=rec(0); if(!ok && nodes>cap) capped=true;
      }
      if(!ok){ (capped?und:fails)+=" "+to_string(b); }
    }
    printf("%d %d",s,v); for(int i=1;i<s;i++) printf(" %d",par[i]); printf(" | F%s | ?%s\n",fails.c_str(),und.c_str());
    fflush(stdout);
  }
}
