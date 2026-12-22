// For every (T', v): is there one component of the j-graph (lines joined when at most j brackets change place) that holds, for
// every allowed p, a p-ready line? j = 0: one line that is ready at every p. Also: does inserting stay in such components (carry)?
// LIFT=1: brackets of leaves of v and of one other node (any one) are not counted when they are such brackets on both sides (the hub is lifted and laid again).
// usage: cover n [dom] [show j]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
int n,N,dom=1,show=-1;unordered_map<string,int>gid;vector<vector<U>>G;vector<string>name;int par_[20];int fnd(int x){while(par_[x]!=x)x=par_[x];return x;}
string code(const vector<vector<int>>&a,int u,int par,int mark=-1){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,mark));sort(c.begin(),c.end());string s=u==mark?"[":"(";for(auto&x:c)s+=x;return s+(u==mark?"]":")");}
void adj(U k,vector<vector<int>>&a){a.assign(n,{});for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;a[i].push_back(i+l);a[i+l].push_back(i);}}
void rec(int l,U k){if(!l){vector<vector<int>>a;adj(k,a);int D=a[0].size(),M=0;for(auto&x:a)M=max(M,(int)x.size());if(dom==1&&D<M||dom==2&&D<3)return;
  string s=code(a,0,-1);auto it=gid.find(s);if(it==gid.end()){it=gid.emplace(s,G.size()).first;G.push_back({});name.push_back(s);}G[it->second].push_back(k);return;}
  for(int i=0;i+l<=N;i++){int x=fnd(i),y=fnd(i+l);if(x==y)continue;par_[x]=y;rec(l-1,k|((U)i<<(4*(l-1))));par_[x]=x;}}
int ready(U k,int*o){int c=0;for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;if(i<s&&s<=i+l){K++;mn=min(mn,l);}}if(K&&mn!=N-K+1)continue;int d=N+1-K;if(s-d>=0)o[c++]=s-d;if(s+d-1<=N)o[c++]=s+d-1;}return c;}
inline int diff(U a,U b){U x=a^b;x|=x>>1;x|=x>>2;x&=0x1111111111111111ULL;return __builtin_popcountll(x);}
int main(int c,char**v){n=atoi(v[1]);N=n-1;if(c>2)dom=atoi(v[2]);if(c>3)show=atoi(v[3]);for(int i=0;i<n;i++)par_[i]=i;rec(N,0);long bad[6]={0},ex=0,big[6]={0},most[6]={0};vector<string>out;
  #pragma omp parallel for schedule(dynamic)
  for(size_t g=0;g<G.size();g++){auto&A=G[g];int m=A.size();vector<vector<int>>a;map<string,int>id;adj(A[0],a);for(int p=1;p<n;p++)if(dom!=1||a[p].size()<a[0].size()){string s=code(a,0,-1,p);if(!id.count(s)){int z=id.size();id[s]=z;}}
    int P=id.size();U full=(1ull<<P)-1,all=0;vector<U>R(m);for(int t=0;t<m;t++){int o[64],q=ready(A[t],o);adj(A[t],a);for(int i=0;i<q;i++)if(o[i]){auto it=id.find(code(a,0,-1,o[i]));if(it!=id.end())R[t]|=1ull<<it->second;}all|=R[t];}
    if(all!=full){
      #pragma omp critical
      ex++;continue;}
    vector<int>uf(m);iota(uf.begin(),uf.end(),0);function<int(int)>f=[&](int x){while(uf[x]!=x)x=uf[x]=uf[uf[x]];return x;};vector<vector<array<int,2>>>e(6);
    static const bool lift=getenv("LIFT");vector<vector<int>>M(m);if(lift)for(int t=0;t<m;t++){adj(A[t],a);int v0=0;for(int w:a[0])if(a[w].size()==1)v0|=1<<w;M[t].push_back(v0);for(int q=1;q<n;q++){int z=0;for(int w:a[q])if(w&&a[w].size()==1)z|=1<<abs(w-q);if(z)M[t].push_back(z|v0);}}
    for(int x=0;x<m;x++)for(int y=0;y<x;y++){int d=diff(A[x],A[y]);if(lift&&d>1){int eq=0;U w=A[x]^A[y];for(int l=1;l<=N;l++)if(!((w>>(4*(l-1)))&15))eq|=1<<l;for(int p:M[x])for(int q:M[y])d=min(d,N-__builtin_popcount(eq|(p&q)));}if(d<=5)e[d].push_back({x,y});}
    for(int j=0;j<=5;j++){for(auto&z:e[j]){int x=f(z[0]),y=f(z[1]);if(x!=y)uf[x]=y;}map<int,pair<U,int>>C;for(int x=0;x<m;x++){auto&z=C[f(x)];z.first|=R[x];z.second++;}bool ok=0,bk=0;int bs=0;U br=0;for(auto&z:C){ok|=z.second.first==full;if(z.second.second>bs)bs=z.second.second,br=z.second.first;}
      #pragma omp critical
      {if(!ok){bad[j]++;if(j==show)out.push_back(name[g]+" lines "+to_string(m)+" p classes "+to_string(P));}if(br!=full)big[j]++;}}}
  printf("n=%d dom=%d trees %zu, some p has no ready line at all: %ld\n no component serves every p:    ",n,dom,G.size(),ex);for(int j=0;j<=5;j++)printf(" j=%d:%ld",j,bad[j]);printf("\n largest component does not:     ");for(int j=0;j<=5;j++)printf(" j=%d:%ld",j,big[j]);puts("");for(auto&s:out)printf("  %s\n",s.c_str());}
