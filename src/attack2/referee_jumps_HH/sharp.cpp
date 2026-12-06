// independent decider: is multiset X (counts of jump values) a jump multiset of a permutation of [1,D]?
#include <bits/stdc++.h>
using namespace std;
int D; int cnt[64]; // index value+D
bool used[32];
bool dfs(int x){
  if(x>D) return true;
  for(int y=1;y<=D;y++){ if(used[y]) continue; int j=y-x+D; if(cnt[j]==0) continue;
    used[y]=1; cnt[j]--; if(dfs(x+1)){used[y]=0;cnt[j]++;return true;} used[y]=0; cnt[j]++; }
  return false;
}
int main(int argc,char**argv){
  int maxD=atoi(argv[1]);
  long total=0, nonjm=0, nonjm_zf=0, nonjm_missing=0, bad=0;
  for(D=2;D<=maxD;D++){
    // enumerate multiplicities of positives 1..D-1 summing to p count, n1,n2,z
    vector<int> m(D,0);
    function<void(int,int)> rec=[&](int v,int left){ // left = remaining slots
      if(v==D){
        int sigma=0,np=0,M=0; for(int u=1;u<D;u++){sigma+=u*m[u];np+=m[u]; if(m[u]) M=u;}
        for(int n2=0;2*n2<=sigma;n2++){ int n1=sigma-2*n2; int z=D-np-n1-n2; if(z<0) continue;
          memset(cnt,0,sizeof cnt); for(int u=1;u<D;u++) cnt[u+D]=m[u]; cnt[-1+D]=n1; cnt[-2+D]=n2; cnt[D]=z;
          memset(used,0,sizeof used); bool ok=dfs(1); total++;
          if(!ok){ nonjm++; if(z==0) nonjm_zf++; bool missing=false; for(int u=1;u<=M;u++) if(!m[u]) missing=true; if(missing) nonjm_missing++; else {bad++; printf("COUNTEREXAMPLE D=%d:",D); for(int u=1;u<D;u++) for(int k=0;k<m[u];k++) printf(" %d",u); for(int k=0;k<n1;k++) printf(" -1"); for(int k=0;k<n2;k++) printf(" -2"); for(int k=0;k<z;k++) printf(" 0"); puts("");} }
        }
        return; }
      for(int k=0;k<=left;k++){ m[v]=k; rec(v+1,left-k);} m[v]=0; };
    rec(1,D);
    printf("D=%d cumulative total %ld nonJM %ld (zero-free %ld), missing-value %ld, interval-P nonJM %ld\n",D,total,nonjm,nonjm_zf,nonjm_missing,bad); fflush(stdout);
  }
}
