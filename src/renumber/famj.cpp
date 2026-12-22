// Lines of one rooted tree with few inner nodes (v on slot 0), listed exactly: inner nodes first, then the leaves by the longest
// missing bracket. Prints: lines, least j with one component of the j-graph serving every allowed p, least j for connected,
// and the lines when few. usage: famj tree [tree ...]   (or trees on stdin); LIFT=1: as in cover.cpp; SHOW=1 prints lines with the p each one serves
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef vector<signed char> Ln; // left end of length l at [l-1]
struct T{int n;vector<vector<int>>ch;vector<int>par,lf;};
T parse(const string&s){T t;t.n=0;vector<int>st;for(char c:s){if(c=='('){int x=t.n++;t.ch.push_back({});t.par.push_back(st.empty()?-1:st.back());if(st.size())t.ch[st.back()].push_back(x);st.push_back(x);}else if(c==')')st.pop_back();}return t;}
string code(const vector<vector<int>>&a,int u,int par,int mark){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,mark));sort(c.begin(),c.end());string s=u==mark?"[":"(";for(auto&x:c)s+=x;return s+(u==mark?"]":")");}
struct Sol{T t;int N;vector<int>in,slot,need;set<Ln>out;Ln cur;U us=0,ul=0;long lim=2000000;
 void leaves(){ // longest missing length
   int l=N;while(l&&(ul>>l&1))l--;if(!l){out.insert(cur);return;}
   for(int w:in)if(need[w])for(int sg:{-1,1}){int y=slot[w]+sg*l;if(y<1||y>N||(us>>y&1))continue;us|=1ull<<y;ul|=1ull<<l;need[w]--;cur[l-1]=min(y,slot[w]);leaves();need[w]++;us&=~(1ull<<y);ul&=~(1ull<<l);}}
 void inner(size_t i){if(i==in.size()){leaves();return;}int w=in[i],q=slot[t.par[w]];for(int y=1;y<=N;y++)if(!(us>>y&1)){int l=abs(y-q);if(ul>>l&1)continue;us|=1ull<<y;ul|=1ull<<l;slot[w]=y;cur[l-1]=min(y,q);inner(i+1);us&=~(1ull<<y);ul&=~(1ull<<l);}}
 void run(){N=t.n-1;need.assign(t.n,0);slot.assign(t.n,0);cur.assign(N,0);in.push_back(0);for(int x=0;x<t.n;x++){if(x&&t.ch[x].size())in.push_back(x);for(int y:t.ch[x])if(t.ch[y].empty())need[x]++;}us=1;slot[0]=0;inner(1);}};
void adj(const Ln&k,vector<vector<int>>&a){int N=k.size();a.assign(N+1,{});for(int l=1;l<=N;l++){int i=k[l-1];a[i].push_back(i+l);a[i+l].push_back(i);}}
int ready(const Ln&k,int*o){int N=k.size(),c=0;for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=k[l-1];if(i<s&&s<=i+l){K++;mn=min(mn,l);}}if(K&&mn!=N-K+1)continue;int d=N+1-K;if(s-d>=0)o[c++]=s-d;if(s+d-1<=N)o[c++]=s+d-1;}return c;}
void go(const string&s){Sol z;z.t=parse(s);z.run();vector<Ln>A(z.out.begin(),z.out.end());int m=A.size(),N=z.N,n=N+1;if(!m){printf("%s no line\n",s.c_str());return;}
 vector<vector<int>>a;map<string,int>id;vector<string>nm;adj(A[0],a);size_t M=0;for(auto&x:a)M=max(M,x.size());bool dom=a[0].size()>=M;for(int p=1;p<n;p++)if(a[p].size()<a[0].size()){string c=code(a,0,-1,p);if(!id.count(c)){int q=id.size();id[c]=q;nm.push_back(c);}}
 U full=(1ull<<id.size())-1,all=0;vector<U>R(m);for(int t=0;t<m;t++){int o[128],q=ready(A[t],o);adj(A[t],a);for(int i=0;i<q;i++)if(o[i]){auto it=id.find(code(a,0,-1,o[i]));if(it!=id.end())R[t]|=1ull<<it->second;}all|=R[t];}
 static const bool lift=getenv("LIFT");vector<vector<U>>LM(m);if(lift)for(int t=0;t<m;t++){adj(A[t],a);U v0=0;for(int w:a[0])if(a[w].size()==1)v0|=1ull<<w;LM[t].push_back(v0);for(int q=1;q<n;q++){U k=0;for(int w:a[q])if(w&&a[w].size()==1)k|=1ull<<abs(w-q);if(k)LM[t].push_back(k|v0);}}
 vector<array<int,3>>e;for(int x=0;x<m;x++)for(int y=0;y<x;y++){int d=0;U eq=0;for(int i=0;i<N;i++)if(A[x][i]!=A[y][i])d++;else eq|=1ull<<(i+1);if(lift&&d>1)for(U p:LM[x])for(U q:LM[y])d=min(d,N-__builtin_popcountll(eq|(p&q)));e.push_back({d,x,y});}sort(e.begin(),e.end());vector<int>uf(m);iota(uf.begin(),uf.end(),0);function<int(int)>f=[&](int x){while(uf[x]!=x)x=uf[x]=uf[uf[x]];return x;};vector<U>C=R;int js=-1,jc=0,comp=m;for(int t=0;t<m;t++)if(R[t]==full)js=0;
 for(auto&q:e){int x=f(q[1]),y=f(q[2]);if(x==y)continue;uf[x]=y;C[y]|=C[x];comp--;jc=q[0];if(js<0&&C[y]==full)js=q[0];}
 printf("%s n=%d %s lines %d ; one component serves every p from j=%d%s ; connected from j=%d\n",s.c_str(),n,dom?"":"(v not largest)",m,js,all!=full?" (some p never ready)":"",jc);
 if(getenv("SHOW")){for(size_t i=0;i<nm.size();i++)printf("   p%zu = %s\n",i,nm[i].c_str());for(int t=0;t<m;t++){printf("   ");for(int l=N;l;l--)printf("%d-%d ",A[t][l-1],A[t][l-1]+l);printf(" serves");for(size_t i=0;i<nm.size();i++)if(R[t]>>i&1)printf(" p%zu",i);puts("");}}}
int main(int c,char**v){if(c>1)for(int i=1;i<c;i++)go(v[i]);else{string s;while(cin>>s)go(s);}}
