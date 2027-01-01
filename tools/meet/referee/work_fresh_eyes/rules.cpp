// Referee A: every injective phi: 0..m-1 -> 0..m+s-1 that keeps lengths distinct in every graceful tree.
// Two old pairs share a graceful tree iff lengths differ and they are not on Lemma 1's exceptional list
// (checked against all trees by pairs.cpp, m <= 12, and by construction by lemma1.py, m <= 40).
// rules m s [print]
#include <bits/stdc++.h>
using namespace std;
int m,s,N,L; int phi[64]; bool used[96]; long long nsol,nodd; int shown;
bool exc(int a,int b,int c,int d){
  auto fam=[&](int a,int b,int c,int d){
    if(a==0&&c==b&&d==L)return true;
    if(a==0&&b==1&&c==1&&d==L-1)return true;
    if(a==1&&b==L-1&&c==L-1&&d==L)return true; return false;};
  return fam(a,b,c,d)||fam(c,d,a,b);
}
vector<pair<int,int>> byLen[96];
void rec(int x){
  if(x==m){nsol++;int d=phi[1]-phi[0];bool ok=abs(d)==1;for(int i=1;i<m;i++)ok&=phi[i]-phi[i-1]==d;
    if(!ok){nodd++;if(shown++<3){printf("   rule:");for(int i=0;i<m;i++)printf(" %d",phi[i]);puts("");}}return;}
  for(int v=0;v<N;v++){ if(used[v])continue; phi[x]=v; int pushed[64],np=0; bool ok=true;
    for(int y=0;y<x&&ok;y++){int l=abs(v-phi[y]);
      for(auto&p:byLen[l]){ if(x-y!=p.second-p.first && !exc(y,x,p.first,p.second)){ok=false;break;} }
      if(ok){byLen[l].push_back({y,x});pushed[np++]=l;}}
    if(ok){used[v]=true;rec(x+1);used[v]=false;}
    while(np)byLen[pushed[--np]].pop_back();
  }
}
int main(int c,char**v){m=atoi(v[1]);s=atoi(v[2]);N=m+s;L=m-1;rec(0);
  printf("m=%d s=%d rules=%lld not_shift_or_mirror=%lld\n",m,s,nsol,nodd);fflush(stdout);}
