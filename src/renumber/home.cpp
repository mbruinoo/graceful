// Home of (T', v) = the largest component of the graph of H(j)-steps (WRITEUP 4b; LIFT=0: plain j-steps). For every allowed p (p != v): does some insert at p
// from home(T') land in home(T' + leaf at p)? Exact. usage: home n j   (T' on n nodes)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;int n,N,J;bool lift=1;int par_[20];int fnd(int x){while(par_[x]!=x)x=par_[x];return x;}
unordered_map<string,int>gid;vector<vector<U>>G;vector<string>nm;
string code(const vector<vector<int>>&a,int u,int par,int mark=-1){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,mark));sort(c.begin(),c.end());string s=u==mark?"[":"(";for(auto&x:c)s+=x;return s+(u==mark?"]":")");}
void adj(U k,vector<vector<int>>&a){a.assign(n,{});for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;a[i].push_back(i+l);a[i+l].push_back(i);}}
void rec(int l,U k){if(!l){vector<vector<int>>a;adj(k,a);for(auto&x:a)if(x.size()>a[0].size())return;string s=code(a,0,-1);auto it=gid.find(s);if(it==gid.end()){it=gid.emplace(s,G.size()).first;G.push_back({});nm.push_back(s);}G[it->second].push_back(k);return;}
  for(int i=0;i+l<=N;i++){int x=fnd(i),y=fnd(i+l);if(x==y)continue;par_[x]=y;rec(l-1,k|((U)i<<(4*(l-1))));par_[x]=x;}}
inline int diff(U a,U b){U x=a^b;x|=x>>1;x|=x>>2;x&=0x1111111111111111ULL;return __builtin_popcountll(x);}
vector<vector<U>> homes(int nn){n=nn;N=n-1;gid.clear();G.clear();nm.clear();for(int i=0;i<n;i++)par_[i]=i;rec(N,0);vector<vector<U>>H(G.size());
 #pragma omp parallel for schedule(dynamic)
 for(size_t g=0;g<G.size();g++){auto&A=G[g];int m=A.size();vector<vector<int>>a,M(m);for(int t=0;t<m;t++){adj(A[t],a);int v0=0;for(int w:a[0])if(a[w].size()==1)v0|=1<<w;M[t].push_back(v0);for(int q=1;q<n;q++){int z=0;for(int w:a[q])if(w&&a[w].size()==1)z|=1<<abs(w-q);if(z)M[t].push_back(z|v0);}}
   vector<int>un(m);iota(un.begin(),un.end(),0);vector<int>best;while(un.size()>best.size()){vector<int>q{un.back()};un.pop_back();for(size_t h=0;h<q.size();h++){int x=q[h];for(size_t i=0;i<un.size();){int y=un[i],d=diff(A[x],A[y]);if(lift&&d>J){int eq=0;U w=A[x]^A[y];for(int l=1;l<=N;l++)if(!((w>>(4*(l-1)))&15))eq|=1<<l;for(int p:M[x])for(int r:M[y])d=min(d,N-__builtin_popcount(eq|(p&r)));}if(d<=J){q.push_back(y);un[i]=un.back();un.pop_back();}else i++;}}if(q.size()>best.size())best=q;}
   for(int x:best)H[g].push_back(A[x]);sort(H[g].begin(),H[g].end());}
 return H;}
mutex mu;int main(int c,char**v){int n0=atoi(v[1]);J=atoi(v[2]);if(getenv("LIFT")&&*getenv("LIFT")=='0')lift=0;auto H0=homes(n0);auto nm0=nm;auto H1=homes(n0+1);auto id1=gid;auto nm1=nm;set<string>good;n=n0;N=n-1;long cs=0,ns=0,nl=0,ins=0,land=0;vector<string>o;
 #pragma omp parallel for schedule(dynamic)
 for(size_t g=0;g<H0.size();g++){map<string,array<long,2>>R;vector<vector<int>>a;adj(H0[g][0],a);size_t D=a[0].size();for(int p=1;p<n;p++)if(a[p].size()<D)R[code(a,0,-1,p)]={0,0};
   for(U k:H0[g]){adj(k,a);for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;for(int q:{s-d,s+d}){if(q<=0||q>N+1)continue;int p=q-(q>s);if(a[p].size()>=D)continue;U r=0;for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15,j=i+l,b=i+(i>=s),e=j+(j>=s);r|=(U)b<<(4*(e-b-1));}r|=(U)min(s,q)<<(4*(d-1));
       auto b=a;b.push_back({p});b[p].push_back(n);string t=code(b,0,-1);auto&z=R[code(a,0,-1,p)];z[0]++;auto&h=H1[id1.at(t)];if(binary_search(h.begin(),h.end(),r)){z[1]++;if(z[1]==1){lock_guard<mutex>_(mu);good.insert(t);}}}}}
   #pragma omp critical
   for(auto&r:R){cs++;ins+=r.second[0];land+=r.second[1];if(!r.second[0])ns++;else if(!r.second[1])nl++;if(!r.second[1])o.push_back(r.first+(r.second[0]?" lands outside":" not served"));}}
 printf("n=%d J=%d %s: cases %ld; home not ready at p %ld; ready but every insert lands outside %ld; share of inserts landing in home %.5f\n",n0,J,lift?"H":"plain",cs,ns,nl,(double)land/ins);for(size_t i=0;i<o.size()&&i<4;i++)printf("   %s\n",o[i].c_str()); long nt=0,bt=0,al=0,ab=0;string e;for(auto&t:nm1){int dep=0;bool lf=0;for(size_t i=0;i+1<t.size();i++){if(t[i]=='('){if(dep==1&&t[i+1]==')')lf=1;dep++;}else dep--;}{al++;if(!good.count(t)&&t.find("((",1)!=string::npos)ab++,fprintf(stderr,"   exception %s\n",t.c_str());}if(lf)continue;nt++;if(!good.count(t))bt++,e+=" "+t;}
 printf("   trees T on %d nodes, no leaf on v: %ld; reached home-to-home for no leaf y: %ld%s\n   all T, v largest, not the star: %ld, for no leaf y: %ld\n",n0+1,nt,bt,e.substr(0,200).c_str(),al-1,ab);}
