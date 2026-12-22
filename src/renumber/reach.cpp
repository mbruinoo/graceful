// Reach_j(n): lines (v on slot 0) reached from the single edge by leaf inserts and re-numberings (same rooted tree, at most j brackets
// change place). Exact, all lines to n nodes. usage: reach nmax j [pairs]. Prints rooted trees that have a line but none reached.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
int n,N,J,PR=0;int par_[20];int fnd(int x){while(par_[x]!=x)x=par_[x];return x;}
string code(const vector<vector<int>>&a,int u,int par){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
vector<U>all;void rec(int l,U k){if(!l){all.push_back(k);return;}for(int i=0;i+l<=N;i++){int x=fnd(i),y=fnd(i+l);if(x==y)continue;par_[x]=y;rec(l-1,k|((U)i<<(4*(l-1))));par_[x]=x;}}
inline int diff(U a,U b){U x=a^b;x|=x>>1;x|=x>>2;x&=0x1111111111111111ULL;return __builtin_popcountll(x);}
bool rem(U k,int a,int b,U&r){r=0;int us=0;for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15,j=i+l;if(i==a||j==a||(b>=0&&(i==b||j==b)))continue;int x=i-(i>a)-(b>=0&&i>b),y=j-(j>a)-(b>=0&&j>b);int d=y-x;if(us>>d&1)return false;us|=1<<d;r|=(U)x<<(4*(d-1));}return true;}
int main(int c,char**v){int nm=atoi(v[1]);J=atoi(v[2]);if(c>3)PR=atoi(v[3]);vector<vector<U>>old(20);old[1]={0};old[2]={0};
 for(n=3;n<=nm;n++){N=n-1;all.clear();for(int i=0;i<n;i++)par_[i]=i;rec(N,0);unordered_map<string,int>gid;vector<vector<int>>G;vector<string>nmv;vector<char>dg,mx;vector<char>re(all.size());vector<string>cs(all.size());
  #pragma omp parallel for schedule(dynamic,256)
  for(size_t t=0;t<all.size();t++){U k=all[t],r;vector<vector<int>>a(n);for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;a[i].push_back(i+l);a[i+l].push_back(i);}cs[t]=code(a,0,-1);vector<int>lf;for(int x=1;x<n;x++)if(a[x].size()==1)lf.push_back(x);
    for(int x:lf)if(!re[t]&&rem(k,x,-1,r)&&binary_search(old[n-1].begin(),old[n-1].end(),r))re[t]=1;if(PR&&n>3)for(int x:lf)for(int y:lf)if(!re[t]&&y<x&&rem(k,x,y,r)&&binary_search(old[n-2].begin(),old[n-2].end(),r))re[t]=1;}
  for(size_t t=0;t<all.size();t++){auto it=gid.find(cs[t]);if(it==gid.end()){it=gid.emplace(cs[t],G.size()).first;G.push_back({});nmv.push_back(cs[t]);U k=all[t];int D[20]={0};for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;D[i]++;D[i+l]++;}dg.push_back(D[0]);mx.push_back(D[0]>=*max_element(D,D+n));}G[it->second].push_back(t);}
  long miss=0,miss3=0,missL=0,got=0;vector<string>o;
  #pragma omp parallel for schedule(dynamic)
  for(size_t g=0;g<G.size();g++){auto&A=G[g];int m=A.size();vector<int>q,un;for(int x:A)(re[x]?q:un).push_back(x);if(J)while(q.size()&&un.size()){int x=q.back();q.pop_back();for(size_t i=0;i<un.size();)if(diff(all[x],all[un[i]])<=J){re[un[i]]=1;q.push_back(un[i]);un[i]=un.back();un.pop_back();}else i++;}
    bool any=0;for(int x:A)any|=re[x];
    if(!any){
      #pragma omp critical
      {miss++;if(dg[g]>=3)miss3++;if(mx[g])missL++;if(dg[g]>=3||mx[g])o.push_back(nmv[g]);}}}
  old[n].clear();for(size_t t=0;t<all.size();t++)if(re[t])old[n].push_back(all[t]);sort(old[n].begin(),old[n].end());
  if(n>=7){printf("n=%d j=%d%s: rooted trees with a line %zu, missed %ld, with deg v >= 3 %ld, v largest %ld; share of lines reached %.4f",n,J,PR?" +pairs":"",G.size(),miss,miss3,missL,(double)old[n].size()/all.size());for(size_t i=0;i<o.size()&&i<3;i++)printf(" %s",o[i].c_str());puts("");}fflush(stdout);}}
