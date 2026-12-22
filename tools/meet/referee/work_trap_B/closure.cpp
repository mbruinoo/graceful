// all lines of paths (v inside or at the end) reachable from the edge at v by leaf and pair steps, v on slot 0. ./closure N
// prints the legs that have a tower; and the longest run of single leaves on one leg with every line of the run not open.
#define main main0
#include "brute.cpp"
#undef main
int main(int c,char**v){int N=atoi(v[1]); K=2; vector<map<Line,array<int,2>>> lev(N+3); lev[2][Line{{1}}]={0,0};
  int best=0,bestE=0; Line wb,we; long back=0; set<pair<int,int>> have;
  for(int m=2;m<=N;m++) for(auto&[L,run]:lev[m]){ int n=L.size(); int a=L[0].size(),b=n>1?L[1].size():0; have.insert({max(a,b),min(a,b)}); bool op=open_(L,m);
    steps(L,m,[&](const Line&M,int k){ if(m+k>N) return; bool o2=open_(M,m+k); if(!op&&o2) back++;
      array<int,2> r={0,0}; if(k==1&&!op){ // which leg grew
         for(int i=0;i<(int)M.size();i++){int was=i<n?L[i].size():0; if((int)M[i].size()==was+1) r[i]=(i<n?run[i]:0)+1;} 
         int i=r[0]?0:1; bool fromempty=(int)M[i].size()==r[i]; if(fromempty){if(r[i]>bestE){bestE=r[i];we=M;}} else if(r[i]>best){best=r[i];wb=M;} }
      Line Q=M; if(Q.size()==2&&Q[1]<Q[0]){swap(Q[0],Q[1]);swap(r[0],r[1]);}
      auto it=lev[m+k].find(Q); if(it==lev[m+k].end()) lev[m+k][Q]=r; else for(int i=0;i<2;i++) it->second[i]=max(it->second[i],r[i]); },2); }
  printf("nodes <= %d, back to an open line: %ld; longest run %d, from an empty leg %d\n",N,back,best,bestE);
  for(auto*W:{&wb,&we}){for(auto&l:*W){printf(" |");for(int s:l)printf(" %d",s);}puts("");}
  int bad=0; for(auto[a,b]:have) if(b>=8&&a>=4*b+13) bad++; printf("legs with b>=8, a>=4b+13 and a tower: %d\n",bad);
  for(int b=1;b<=N/2;b++){int mx=0,cnt=0;for(auto[x,y]:have)if(y==b&&x+y+1<=N){mx=max(mx,x);cnt++;} printf("b=%d: %d values a, largest %d\n",b,cnt,mx);} }
