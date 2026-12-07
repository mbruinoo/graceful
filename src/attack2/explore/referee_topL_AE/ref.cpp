// independent referee enumerator for top blocks. usage: ref m Nmax dec(0/1) cap
#include <bits/stdc++.h>
using namespace std;
int m,N,K,dec_; vector<int> Ls; long long cap_;
int lab[40], used_l[80], used_x[80]; int xs[20][20];
long long found, bad; bool viol_ineq;
long long checkedStar, capBad;
int Bc(int l,int j){return min(4*j,2*l-1);}
void test(){
  // coins
  vector<int> w(m+N+2,0); long long sw=0,sv=0;
  for(int i=0;i<K;i++){int l=Ls[i];
    vector<int> c(l,0);
    for(int j=1;j<l;j++){int a=xs[i][j-1],b=xs[i][j]; // edge j+1 in 1-based
      int lo=min(a,b); w[lo]+=2;}
    w[xs[i][l-1]]+=1;
    // per-leg prefix caps
    vector<pair<int,int>> v; for(int j=0;j<l;j++){int x=xs[i][j]; v.push_back({x,w[x]});}
    // leg-local coins need leg-local counts: recompute
    vector<int> lc(l,0);
    for(int j=1;j<l;j++){ int a=xs[i][j-1],b=xs[i][j]; if(a<b) lc[j-1]+=2; else lc[j]+=2;}
    lc[l-1]+=1;
    vector<pair<int,int>> s; for(int j=0;j<l;j++) s.push_back({xs[i][j],lc[j]});
    sort(s.begin(),s.end()); int acc=0;
    for(int j=1;j<=l;j++){acc+=s[j-1].second; if(acc>Bc(l,j)) capBad++;}
  }
  for(int v=m+1;v<=m+N;v++){sw+=(long long)w[v]*v; sv+=v;}
  checkedStar++; if(sw!=sv) bad++;
}
bool stop;
void rec(int i,int j,int prev){
  if(stop) return;
  if(i==K){found++; if(found<=cap_) test(); if(found>=cap_) stop=true; return;}
  if(j==Ls[i]){rec(i+1,0,0);return;}
  for(int x=m+1;x<=m+N;x++){ if(used_x[x]) continue;
    if(j==0 && i>0 && Ls[i]==Ls[i-1] && x<=xs[i-1][0]) continue;
    int L=abs(x-prev); if(L<m+1||L>m+N||used_l[L]) continue;
    if(dec_ && j>0 && L>=abs(prev-(j>=2?xs[i][j-2]:0))) continue;
    used_x[x]=used_l[L]=1; xs[i][j]=x; rec(i,j+1,x); used_x[x]=used_l[L]=0;
  }
}
void parts(int rem,int maxp,vector<int>&cur,vector<vector<int>>&out){
  if(rem==0){out.push_back(cur);return;}
  for(int p=min(rem,maxp);p>=1;p--){cur.push_back(p);parts(rem-p,p,cur,out);cur.pop_back();}
}
int main(int argc,char**argv){
  m=atoi(argv[1]); int Nmax=atoi(argv[2]); dec_=atoi(argv[3]); cap_=atoll(argv[4]);
  long long nIneqOK=0,nIneqNo=0,viol=0,exist=0,noexistOK=0; long long totbad=0,totcap=0,tot=0,totpart=0;
  for(N=1;N<=Nmax;N++){
    vector<vector<int>> P; vector<int> cur; parts(N,N,cur,P);
    for(auto&p:P){ Ls=p; K=p.size(); int E=0,O=0; for(int l:p)(l%2?O:E)++;
      int Nk=N-K; bool ok;
      if(Nk==0) ok=true; else ok = (2LL*m*Nk <= (long long)(K-1)*Nk+(long long)E*O);
      memset(used_l,0,sizeof used_l);memset(used_x,0,sizeof used_x);
      found=0;bad=0;checkedStar=0;capBad=0;stop=false; rec(0,0,0);
      totpart++;
      if(found>0){exist++; if(!ok){viol++; printf("VIOLATION m=%d legs:",m);for(int l:p)printf(" %d",l);puts("");}
        totbad+=bad;totcap+=capBad;tot+=checkedStar;}
      if(ok)nIneqOK++; else nIneqNo++;
      if(ok&&found==0)noexistOK++;
    }
  }
  printf("m=%d Nmax=%d dec=%d cap=%lld: partitions=%lld ineqOK=%lld ineqFail=%lld exist=%lld violations=%lld okButNoBlock=%lld blocksChecked=%lld starBad=%lld capBad=%lld\n",m,Nmax,dec_,cap_,totpart,nIneqOK,nIneqNo,exist,viol,noexistOK,tot,totbad,totcap);
}
