// Same grouping as scan.cpp, for larger n. For every (T', v): the least j for which the graph on its lines (at most j brackets
// change place) is connected (bottleneck), and the loneliest line (fewest brackets to its nearest other line).
// usage: lonely n [dom]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
int n,N,dom=1;unordered_map<string,int>gid;vector<vector<U>>G;vector<string>name;int par_[20];int fnd(int x){while(par_[x]!=x)x=par_[x];return x;}
string code(const vector<vector<int>>&a,int u,int par){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
void rec(int l,U k){if(!l){vector<vector<int>>a(n);for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;a[i].push_back(i+l);a[i+l].push_back(i);}int D=a[0].size(),M=0;for(auto&x:a)M=max(M,(int)x.size());if(dom==1&&D<M||dom==2&&D<3)return;
  string s=code(a,0,-1);auto it=gid.find(s);if(it==gid.end()){it=gid.emplace(s,G.size()).first;G.push_back({});name.push_back(s);}G[it->second].push_back(k);return;}
  for(int i=0;i+l<=N;i++){int x=fnd(i),y=fnd(i+l);if(x==y)continue;par_[x]=y;rec(l-1,k|((U)i<<(4*(l-1))));par_[x]=x;}}
inline int diff(U a,U b){U x=a^b;x|=x>>1;x|=x>>2;x&=0x1111111111111111ULL;return __builtin_popcountll(x);}
string sh(U k){string s;for(int l=N;l;l--){int i=(k>>(4*(l-1)))&15;s+=to_string(i)+"-"+to_string(i+l)+" ";}return s;}
int main(int c,char**v){n=atoi(v[1]);N=n-1;if(c>2)dom=atoi(v[2]);for(int i=0;i<n;i++)par_[i]=i;rec(N,0);vector<long>B(20),Lo(20);vector<array<string,2>>ex(20),el(20);long L=0;
  #pragma omp parallel for schedule(dynamic)
  for(size_t g=0;g<G.size();g++){auto&a=G[g];int m=a.size();if(m==1){
      #pragma omp critical
      B[0]++,L++;continue;}
    vector<int>uf(m);iota(uf.begin(),uf.end(),0);function<int(int)>f=[&](int x){while(uf[x]!=x)x=uf[x]=uf[uf[x]];return x;};vector<int>lo(m,99);int comp=m,bot=0;
    for(int x=0;x<m;x++)for(int y=0;y<x;y++){int d=diff(a[x],a[y]);lo[x]=min(lo[x],d);lo[y]=min(lo[y],d);if(d<=4){int p=f(x),q=f(y);if(p!=q)uf[p]=q,comp--,bot=max(bot,d);}}
    if(bot<3||comp>1)bot=0; // recompute exactly below when needed
    for(int j=5;comp>1&&j<=N;j++){map<int,int>z;for(int x=0;x<m;x++)z[f(x)]++;int gi=0,gs=0;for(auto&e:z)if(e.second>gs)gs=e.second,gi=e.first;vector<int>out;for(int x=0;x<m;x++)if(f(x)!=gi)out.push_back(x);
      for(int x:out)for(int y=0;y<m;y++)if(diff(a[x],a[y])<=j){int p=f(x),q=f(y);if(p!=q)uf[p]=q,comp--;}if(comp==1)bot=j;}
    if(!bot)bot=4; // at most 4
    int w=0;for(int x=1;x<m;x++)if(lo[x]>lo[w])w=x;
    #pragma omp critical
    {L+=m;B[bot]++;if(ex[bot][0].empty())ex[bot]={name[g],to_string(m)};for(int x:lo)Lo[x]++;if(el[lo[w]][0].empty())el[lo[w]]={name[g]+" of "+to_string(m),sh(a[w])};}}
  printf("n=%d dom=%d trees %zu lines %ld\n bottleneck (4 = at most 4; 0 = one line):",n,dom,G.size(),L);for(int j=0;j<20;j++)if(B[j])printf(" %d:%ld",j,B[j]);puts("");for(int j=6;j<20;j++)if(B[j])printf("  j=%d e.g. %s (%s lines)\n",j,ex[j][0].c_str(),ex[j][1].c_str());
  printf(" brackets to the nearest other line:");for(int j=0;j<20;j++)if(Lo[j])printf(" %d:%ld",j,Lo[j]);puts("");for(int j=4;j<20;j++)if(Lo[j])printf("  %d: %s : %s\n",j,el[j][0].c_str(),el[j][1].c_str());}
