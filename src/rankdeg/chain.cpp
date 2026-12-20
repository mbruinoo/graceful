// Shift-closed realisation of a degree sequence b on vertices 0..M-1, built vertex by vertex.
// A shift-closed graph is a nested chain of right-jump sets R_0 ⊇ R_1 ⊇ ... with R_j ⊆ [1, M-1-j];
// edges (j, j+d) for d in R_j.  t_d = #{j : d in R_j}.
// Modes:  ./chain exh M RULE   : every nonincreasing graphical b on M vertices; greedy (no backtrack) with RULE,
//                                 then DFS if greedy fails; reports greedy failures and DFS failures.
//         ./chain rnd M N RULE seed : N random nonincreasing graphical b on M vertices (uniform-ish sampling).
// RULE 0: keep jumps whose targets have largest residual need, ties -> smaller d
// RULE 1: same, ties -> larger d
// RULE 2: largest need, ties -> keep the jump with the smallest current t-count... (= smaller d as proxy) ; reserved
#include <bits/stdc++.h>
using namespace std;
int M, RULE; vector<int> b; long long nodes;
bool eg(vector<int> s){ sort(s.rbegin(),s.rend()); long long S=0; for(int x:s)S+=x; if(S%2) return false; int n=s.size();
  for(int k=1;k<=n;k++){ long long L=0,R=(long long)k*(k-1); for(int i=0;i<k;i++)L+=s[i]; for(int i=k;i<n;i++)R+=min(s[i],k); if(L>R) return false;} return true;}
vector<int> recv; vector<vector<int>> chainR;
// order available jumps by priority
vector<int> order(int j, const vector<int>& A){
  vector<int> o=A;
  sort(o.begin(),o.end(),[&](int x,int y){ int nx=b[j+x]-recv[j+x], ny=b[j+y]-recv[j+y];
     if(nx!=ny) return nx>ny; return RULE==1? x>y : x<y;});
  return o;
}
bool feasible_prune(int j){ // cheap: every later vertex v needs b_v - recv_v >=0 and <= what it could still get
  for(int v=j;v<M;v++){ int need=b[v]-recv[v]; if(need<0) return false; }
  return true;
}
bool dfs(int j, const vector<int>& prev, bool greedyOnly){
  nodes++; if(nodes>20000000) return false;
  if(j==M) return true;
  int k=b[j]-recv[j]; if(k<0) return false;
  vector<int> A; for(int d:prev) if(j+d<=M-1) A.push_back(d);
  if((int)A.size()<k) return false;
  vector<int> o=order(j,A);
  // targets must have positive need
  // enumerate k-subsets of o in lexicographic order of o (greedy first)
  int n=o.size(); vector<int> idx(k); iota(idx.begin(),idx.end(),0);
  while(true){
    bool ok=true; for(int q=0;q<k;q++) if(b[j+o[idx[q]]]-recv[j+o[idx[q]]]<=0){ok=false;break;}
    if(ok){ vector<int> Rj; for(int q=0;q<k;q++){Rj.push_back(o[idx[q]]); recv[j+o[idx[q]]]++;}
      chainR[j]=Rj; bool r=feasible_prune(j+1)&&dfs(j+1,Rj,greedyOnly);
      for(int q=0;q<k;q++) recv[j+o[idx[q]]]--;
      if(r) return true; }
    if(greedyOnly) return false;
    int q=k-1; while(q>=0 && idx[q]==n-k+q) q--; if(q<0) break; idx[q]++; for(int r=q+1;r<k;r++) idx[r]=idx[r-1]+1;
  }
  return false;
}
int solve(bool greedyOnly){ recv.assign(M,0); chainR.assign(M,{}); vector<int> all; for(int d=1;d<M;d++) all.push_back(d); nodes=0; return dfs(0,all,greedyOnly)?1:0;}
void pr(){ for(int x:b) printf("%d ",x); }
int main(int argc,char**argv){
  string mode=argv[1]; M=atoi(argv[2]);
  if(mode=="exh"){ RULE=atoi(argv[3]); long long tot=0,gf=0,df=0; int shown=0;
    b.assign(M,0);
    function<void(int,int)> gen=[&](int i,int mx){ if(i==M){ if(!eg(b)) return; tot++;
        if(!solve(true)){ gf++; if(shown<5){printf("greedy fails: ");pr();printf("\n");shown++;}
          if(!solve(false)){ df++; printf("NO REALISATION: ");pr();printf("\n");} } return;}
      for(int x=mx;x>=0;x--){ b[i]=x; gen(i+1,x);} };
    gen(0,M-1);
    printf("M=%d graphical nonincreasing %lld greedy failures %lld no realisation %lld\n",M,tot,gf,df);
  } else { int N=atoi(argv[3]); RULE=atoi(argv[4]); mt19937 rng(atoi(argv[5])); long long tot=0,gf=0,df=0,unk=0;
    while(tot<N){ // random graph G(M,p) degree sequence, sorted
      double p=uniform_real_distribution<double>(0.05,0.95)(rng); vector<int> d(M,0);
      for(int i=0;i<M;i++)for(int j=i+1;j<M;j++) if(uniform_real_distribution<double>(0,1)(rng)<p){d[i]++;d[j]++;}
      sort(d.rbegin(),d.rend()); b=d; tot++;
      if(!solve(true)){ gf++; if(!solve(false)){ if(nodes>20000000){unk++;printf("UNKNOWN: ");} else {df++;printf("NO REALISATION: ");} pr();printf("\n");} } }
    printf("M=%d samples %lld greedy failures %lld no realisation %lld unresolved %lld\n",M,tot,gf,df,unk);
  }
}
