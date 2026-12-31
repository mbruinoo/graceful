// Most different lengths of a tree numbering, by annealing (a lower bound; certificates re-checked in check.py).
// stops as soon as min(n-1, ceil(10n/13)) different lengths are reached.
// stdin: lines "id n p1 .. p_{n-1} w"  (parent of node i; w = node that must get label 0, or -1)
// argv: mode (0 = bipartite, 1 = any), restarts, iterations
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
  int mode=atoi(argv[1]); int R=atoi(argv[2]); long IT=atol(argv[3]);
  string id; int n; mt19937 rng(12345);
  while(cin>>id>>n){
    vector<int>p(n,-1),col(n,0); for(int i=1;i<n;i++){cin>>p[i]; col[i]=col[p[i]]^1;} int w; cin>>w;
    vector<vector<int>>adj(n); for(int i=1;i<n;i++){adj[i].push_back(p[i]);adj[p[i]].push_back(i);}
    int goal=min(n-1,(10*n+12)/13); int best=-1; vector<int>bl;
    for(int r=0;r<R && best<goal;r++){
      vector<int>lab(n),cnt(n,0);
      int low = w>=0? col[w] : (r&1);
      {vector<int>o(n); iota(o.begin(),o.end(),0); shuffle(o.begin(),o.end(),rng);
       if(mode==0) stable_sort(o.begin(),o.end(),[&](int a,int b){return (col[a]!=low)<(col[b]!=low);});
       for(int i=0;i<n;i++)lab[o[i]]=i;
       if(w>=0){for(int i=0;i<n;i++)if(lab[i]==0){swap(lab[i],lab[w]);break;}} }
      int size=0; for(int i=1;i<n;i++){ if(cnt[abs(lab[i]-lab[p[i]])]++==0) size++; }
      // score: distinct lengths
      double T0=0.6,T1=0.03;
      int here=size; if(here>best){best=here;bl=lab;}
      for(long it=0;it<IT && best<goal;it++){
        int a=rng()%n,b=rng()%n; if(a==b||a==w||b==w) continue; if(mode==0&&col[a]!=col[b])continue;
        double T=T0*pow(T1/T0,(double)it/IT);
        int before=size;
        auto rem=[&](){for(int x:adj[a]){if(--cnt[abs(lab[a]-lab[x])]==0)size--;} for(int x:adj[b]){if(x==a)continue; if(--cnt[abs(lab[b]-lab[x])]==0)size--;}};
        auto add=[&](){for(int x:adj[a]){if(cnt[abs(lab[a]-lab[x])]++==0)size++;} for(int x:adj[b]){if(x==a)continue; if(cnt[abs(lab[b]-lab[x])]++==0)size++;}};
        rem(); swap(lab[a],lab[b]); add();
        if(size<before && (rng()%1000000)/1e6 > exp((size-before)/T)){ rem(); swap(lab[a],lab[b]); add(); }
        else if(size>best){best=size;bl=lab;}
      }
    }
    printf("%s %d %d",id.c_str(),n,best); for(int x:bl)printf(" %d",x); printf("\n"); fflush(stdout);
  }
}
