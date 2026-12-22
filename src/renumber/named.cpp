// Named moves on the lines of a fixed (T', v), v of largest degree: share of (line, p) that reaches a p-ready line, connected trees, cases where all lines reach. usage: named n
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;int n,N;unordered_map<string,int>gid;vector<vector<U>>G;int par_[20];int fnd(int x){while(par_[x]!=x)x=par_[x];return x;}
string code(const vector<vector<int>>&a,int u,int par,int mark=-1){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,mark));sort(c.begin(),c.end());string s=u==mark?"[":"(";for(auto&x:c)s+=x;return s+(u==mark?"]":")");}
void adj(U k,vector<vector<int>>&a){a.assign(n,{});for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;a[i].push_back(i+l);a[i+l].push_back(i);}}
void rec(int l,U k){if(!l){vector<vector<int>>a;adj(k,a);for(auto&x:a)if(x.size()>a[0].size())return;string s=code(a,0,-1);auto it=gid.find(s);if(it==gid.end()){it=gid.emplace(s,G.size()).first;G.push_back({});}G[it->second].push_back(k);return;}
  for(int i=0;i+l<=N;i++){int x=fnd(i),y=fnd(i+l);if(x==y)continue;par_[x]=y;rec(l-1,k|((U)i<<(4*(l-1))));par_[x]=x;}}
int ready(U k,int*o){int c=0;for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;if(s-d>=0)o[c++]=s-d;if(s+d-1<=N)o[c++]=s+d-1;}return c;}
inline int diff(U a,U b){U x=a^b;x|=x>>1;x|=x>>2;x&=0x1111111111111111ULL;return __builtin_popcountll(x);}
int main(int c,char**v){n=atoi(v[1]);N=n-1;for(int i=0;i<n;i++)par_[i]=i;rec(N,0);
 const char*nm[]={"re-hang 2 nodes","re-hang up to 3","re-hang up to 4","fold and refold, 2 nodes","fold and refold, up to 3","fold and refold, up to 4","fold and refold, any","transfers between two nodes, any number","leaf off and in again elsewhere","that + 2 brackets","2 brackets, any","that + transfers any number","2 brackets + leaf off/in + transfers","3 brackets, any"};const int M=14;long co[M]={0},al[M]={0},cs=0,tot=0;double re[M]={0};
 #pragma omp parallel for schedule(dynamic)
 for(size_t g=0;g<G.size();g++){auto&A=G[g];int m=A.size();vector<vector<int>>a;map<string,vector<char>>rd;adj(A[0],a);for(int p=1;p<n;p++)if(a[p].size()<a[0].size())rd[code(a,0,-1,p)].assign(m,0);vector<array<char,16>>P(m);vector<set<U>>off(m);
   for(int t=0;t<m;t++){adj(A[t],a);P[t].fill(0);vector<int>st{0};vector<char>se(n);se[0]=1;while(st.size()){int u=st.back();st.pop_back();for(int w:a[u])if(!se[w])se[w]=1,P[t][w]=u,st.push_back(w);}int o[64],q=ready(A[t],o);for(int i=0;i<q;i++)if(o[i]){auto it=rd.find(code(a,0,-1,o[i]));if(it!=rd.end())it->second[t]=1;}
     for(int x=1;x<n;x++)if(a[x].size()==1){int us=0;U r=0;bool ok=1;for(int l=1;l<=N&&ok;l++){int i=(A[t]>>(4*(l-1)))&15,j=i+l;if(i==x||j==x)continue;int e=i-(i>x),d=(j-(j>x))-e;if(us>>d&1)ok=0;us|=1<<d;r|=(U)e<<(4*(d-1));}if(ok)off[t].insert(r);}}
   long c2[M]={0},a2[M]={0};double r2[M]={0};vector<vector<vector<int>>>nb(M,vector<vector<int>>(m));
   for(int x=0;x<m;x++)for(int y=0;y<x;y++){int d=diff(A[x],A[y]);int Z=0,k=0,pi=0;set<int>pp;bool two=1;for(int q=1;q<n;q++)if(P[x][q]!=P[y][q]){k++;Z|=1<<q;pi|=1<<abs(q-P[x][q]);pp.insert(P[x][q]);pp.insert(P[y][q]);}bool fold=Z==pi,tr=pp.size()==2;bool lf=0;for(U r:off[x])if(off[y].count(r)){lf=1;break;}bool f[M]={k<=2,k<=3,k<=4,fold&&k<=2,fold&&k<=3,fold&&k<=4,fold,tr,lf,lf||d<=2,d<=2,d<=2||tr,d<=2||lf||tr,d<=3};for(int i=0;i<M;i++)if(f[i])nb[i][x].push_back(y),nb[i][y].push_back(x);}
   int cc=0;for(auto&r:rd){bool any=0;for(char z:r.second)any|=z;cc+=any;}
   for(int i=0;i<M;i++){auto run=[&](vector<int>q){vector<char>s(m);for(int x:q)s[x]=1;for(size_t h=0;h<q.size();h++)for(int w:nb[i][q[h]])if(!s[w])s[w]=1,q.push_back(w);return (int)q.size();};if(run({0})==m)c2[i]=1;for(auto&r:rd){vector<int>q;for(int x=0;x<m;x++)if(r.second[x])q.push_back(x);if(q.empty())continue;int z=run(q);r2[i]+=z;a2[i]+=z==m;}}
   #pragma omp critical
   {cs+=cc;tot+=(long)cc*m;for(int i=0;i<M;i++)co[i]+=c2[i],al[i]+=a2[i],re[i]+=r2[i];}}
 printf("n=%d trees %zu cases %ld\n",n,G.size(),cs);for(int i=0;i<M;i++)printf("  %-42s connected %5ld ; all lines reach %6ld ; share reaching %.3f\n",nm[i],co[i],al[i],re[i]/tot);}
