// two bare legs (a, M-a), a>=2, at v with t empty slots: random longest-arc-first search for one filling of each case; every hit checked again.
#include <bits/stdc++.h>
using namespace std;int M,T,deg_[40],c[24][24],A[24],B[24];mt19937 rg(5);long nodes_;set<int> got;
bool full(){for(int a=2;a<=M/2;a++)if(!got.count(a))return 0;return 1;}
void hit(){vector<int> ad[24];for(int l=1;l<=M;l++){ // place of node i>=1 is i-1, v is at -(T+1)
    int x=A[l]?A[l]-1:-(T+1),y=B[l]-1;if(y-x!=l)abort();ad[A[l]].push_back(B[l]);ad[B[l]].push_back(A[l]);}
  if(ad[0].size()!=2)return;int s[2];for(int k=0;k<2;k++){int p=0,x=ad[0][k];s[k]=1;for(;;){int nx=-1;for(int y:ad[x])if(y!=p)nx=y;if(ad[x].size()>2)abort();if(nx<0)break;p=x;x=nx;s[k]++;}}
  if(s[0]+s[1]!=M)abort();int a=min(s[0],s[1]);if(a>=2)got.insert(a);}
void rec(int l){if(++nodes_>20000)return;if(!l){hit();return;}
  int o[24],k=0;if(l>=T+1&&deg_[0]<2)o[k++]=0;for(int i=1;i+l<=M;i++)o[k++]=i;shuffle(o,o+k,rg);
  if(deg_[0]<2&&deg_[0]+(l-T)<2)return;                 // v still needs its two arcs, all longer than T
  for(int q=0;q<k;q++){int i=o[q],j=i?i+l:l-T;if(deg_[i]>=2||deg_[j]>=2||c[l][i]==c[l][j])continue;
    A[l]=i;B[l]=j;deg_[i]++;deg_[j]++;for(int z=0;z<=M;z++)c[l-1][z]=c[l][z]==c[l][i]?c[l][j]:c[l][z];rec(l-1);deg_[i]--;deg_[j]--;if(nodes_>20000)return;}}
int main(int n,char**v){M=atoi(v[1]);double lim=atof(v[2]);int tot=0,ok=0;string miss;for(T=0;T<=M-2;T++){got.clear();auto t0=chrono::steady_clock::now();
   while(!full()&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()<lim){nodes_=0;memset(deg_,0,sizeof deg_);for(int i=0;i<=M;i++)c[M][i]=i;rec(M);}
   for(int a=2;a<=M/2;a++){tot++;if(got.count(a))ok++;else miss+=" ("+to_string(a)+","+to_string(M-a)+",t="+to_string(T)+")";}}
  printf("M %d cases %d found %d open:%s\n",M,tot,ok,miss.c_str());}
