// Independent brute force for top blocks (referee BE). Legs of lengths 1..4 at centre 0,
// labels and lengths both exactly m+1..m+N, lengths strictly decreasing outward.
// mode 0: existence; mode 1: enumerate all blocks (cap) and test prefix bound W_t <= U_t.
#include <bits/stdc++.h>
using namespace std;
int m,N,lo,hi,K; vector<int> L; // leg lengths, sorted desc
vector<vector<int>> lab; bool ul[64],ud[64]; long long found,cap; int mode; long long prefviol=0;
int n1,kp;
vector<int> incAll; // increments of nonleaf legs (desc), for U_t
bool checkPrefix(){
  // coins per label
  int c[64]={0};
  for(int i=0;i<K;i++){int l=L[i]; vector<int>&x=lab[i];
    c[x[l-1]]+=1; // tip
    for(int j=1;j<l;j++){ c[min(x[j-1],x[j])]+=2; } }
  int W=0;
  for(int t=0;t<N;t++){ // W_t = coins on ranks 1..t
    if(t>0) W+=c[m+t];
    int J=max(0,min(N-t,m+1)-kp); int lv=n1-J; if(lv<0) return false;
    vector<int> inc=incAll; for(int q=0;q<lv;q++) inc.push_back(1);
    sort(inc.rbegin(),inc.rend()); int U=0; for(int q=0;q<t&&q<(int)inc.size();q++) U+=inc[q];
    if(W>U) return false; }
  // also check top window: leaves count with label >= N
  return true;
}
bool dfs(int i,int j,int prevlen,int prevlab){
  if(i==K){ found++; if(mode==1){ if(!checkPrefix()) prefviol++; return found>=cap;} return true; }
  int l=L[i];
  if(j==0){
    int ub=hi; if(i>0&&L[i-1]==l) ub=lab[i-1][0]-1; // symmetry
    for(int x=ub;x>=lo;x--){ if(ul[x]||ud[x]) continue;
      ul[x]=ud[x]=1; lab[i][0]=x;
      bool r = (l==1)? dfs(i+1,0,0,0) : dfs(i,1,x,x);
      ul[x]=ud[x]=0; if(r) return true; }
    return false;
  }
  for(int x=lo;x<=hi;x++){ if(ul[x]) continue; int d=abs(x-prevlab); if(d<lo||d>=prevlen||ud[d]) continue;
    ul[x]=ud[d]=1; lab[i][j]=x;
    bool r=(j+1==l)? dfs(i+1,0,0,0) : dfs(i,j+1,d,x);
    ul[x]=ud[d]=0; if(r) return true; }
  return false;
}
int main(int argc,char**argv){
  int Nmax=atoi(argv[1]); mode=argc>2?atoi(argv[2]):0; cap=argc>3?atoll(argv[3]):1000000;
  for(m=0;m<=3;m++) for(int a=0;a<=Nmax;a++) for(int b=0;2*b<=Nmax;b++) for(int c=0;3*c<=Nmax;c++) for(int d=0;4*d<=Nmax;d++){
    N=a+2*b+3*c+4*d; if(N==0||N>Nmax) continue;
    L.clear(); for(int q=0;q<d;q++)L.push_back(4); for(int q=0;q<c;q++)L.push_back(3); for(int q=0;q<b;q++)L.push_back(2); for(int q=0;q<a;q++)L.push_back(1);
    K=L.size(); lab.assign(K,vector<int>(4)); lo=m+1; hi=m+N; memset(ul,0,sizeof ul); memset(ud,0,sizeof ud);
    n1=a; kp=b+c+d; incAll.clear();
    for(int l: L) if(l>=2){ for(int q=0;q<(l+1)/2-1;q++) incAll.push_back(4); incAll.push_back(l%2==0?3:1);} 
    found=0; prefviol=0;
    auto t0=chrono::steady_clock::now();
    dfs(0,0,0,0);
    double s=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
    printf("%d %d %d %d %d %d %lld %lld %.2f\n",m,a,b,c,d,N,found,prefviol,s); fflush(stdout);
  }
}
