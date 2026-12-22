// C(j): for every (T, v), T on n+1 nodes, no leaf on v: is there a leaf y such that every line of T - y reaches a line ready for y by re-numberings of
// at most j brackets? C'(j): the same for the lines of T - y from which some leaf comes off alone. Exact. usage: closed n   (T has n+1 nodes)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;int n,N;unordered_map<string,int>gid;vector<vector<U>>G;int par_[20];int fnd(int x){while(par_[x]!=x)x=par_[x];return x;}
string code(const vector<vector<int>>&a,int u,int par,int mark=-1){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,mark));if(u==mark)c.push_back("()");sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";} // mark: leaf added there
void adj(U k,vector<vector<int>>&a){a.assign(n,{});for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;a[i].push_back(i+l);a[i+l].push_back(i);}}
void rec(int l,U k){if(!l){vector<vector<int>>a;adj(k,a);size_t D=a[0].size();for(auto&x:a)if(x.size()>D)return;string s=code(a,0,-1);auto it=gid.find(s);if(it==gid.end()){it=gid.emplace(s,G.size()).first;G.push_back({});}G[it->second].push_back(k);return;}
  for(int i=0;i+l<=N;i++){int x=fnd(i),y=fnd(i+l);if(x==y)continue;par_[x]=y;rec(l-1,k|((U)i<<(4*(l-1))));par_[x]=x;}}
int ready(U k,int*o){int c=0;for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;if(s-d>=0)o[c++]=s-d;if(s+d-1<=N)o[c++]=s+d-1;}return c;}
inline int diff(U a,U b){U x=a^b;x|=x>>1;x|=x>>2;x&=0x1111111111111111ULL;return __builtin_popcountll(x);}
bool peels(U k,const vector<vector<int>>&a){for(int x=1;x<n;x++)if(a[x].size()==1){int us=0;bool ok=1;for(int l=1;l<=N&&ok;l++){int i=(k>>(4*(l-1)))&15,j=i+l;if(i==x||j==x)continue;int d=l-(i<x&&x<j);if(us>>d&1)ok=0;us|=1<<d;}if(ok)return 1;}return 0;}
int main(int c,char**v){n=atoi(v[1]);N=n-1;for(int i=0;i<n;i++)par_[i]=i;rec(N,0);map<string,array<int,14>>T; // T -> best over y: [j]=C, [7+j]=C'
 #pragma omp parallel for schedule(dynamic)
 for(size_t g=0;g<G.size();g++){auto&A=G[g];int m=A.size();vector<vector<int>>a;map<string,vector<char>>rd;adj(A[0],a);if(0){}for(int p=1;p<n;p++)if(a[p].size()<a[0].size()){string s=code(a,0,-1,p);if(s.find("(()")!=0||1)rd[s].assign(m,0);}vector<char>pe(m);
   for(int t=0;t<m;t++){adj(A[t],a);pe[t]=peels(A[t],a);int o[64],q=ready(A[t],o);for(int i=0;i<q;i++)if(o[i]){auto it=rd.find(code(a,0,-1,o[i]));if(it!=rd.end())it->second[t]=1;}}
   vector<vector<pair<int,char>>>nb(m);for(int x=0;x<m;x++)for(int y=0;y<x;y++){int d=diff(A[x],A[y]);if(d<=5)nb[x].push_back({y,d}),nb[y].push_back({x,d});}
   for(auto&r:rd){array<int,14>z{};for(int j=1;j<=6;j++){vector<char>s(m);vector<int>q;for(int x=0;x<m;x++)if(r.second[x])s[x]=1,q.push_back(x);if(q.empty())break;if(j<6)for(size_t i=0;i<q.size();i++)for(auto&w:nb[q[i]])if(w.second<=j&&!s[w.first])s[w.first]=1,q.push_back(w.first);bool all=1,al2=1;for(int x=0;x<m;x++)if(!s[x]){all=0;if(pe[x])al2=0;}if(j==6)all=al2=1;z[j]=all;z[7+j]=al2;}
     #pragma omp critical
     {auto&w=T[r.first];for(int i=0;i<14;i++)w[i]|=z[i];}}}
 long tot=0,f[14]={0};vector<string>ex[14];for(auto&t:T){ // skip T with a leaf on v
   int dep=0;bool lf=0;for(size_t i=0;i+1<t.first.size();i++){if(t.first[i]=='('){if(dep==1&&t.first[i+1]==')')lf=1;dep++;}else dep--;}if(lf)continue;tot++;for(int i=1;i<14;i++)if(!t.second[i]&&i!=7){f[i]++;if(ex[i].size()<3)ex[i].push_back(t.first);}}
 printf("T on %d nodes, v largest, no leaf on v: %ld. no good leaf:  C(j) j=1..5:",n+1,tot);for(int j=1;j<=5;j++)printf(" %ld",f[j]);printf("   C'(j):");for(int j=1;j<=5;j++)printf(" %ld",f[7+j]);printf("   no line ready at all: %ld",f[6]);puts("");for(int i:{3,4,10,11})for(auto&s:ex[i])printf("    %s(%d) fails %s\n",i<7?"C":"C'",i<7?i:i-7,s.c_str());}
