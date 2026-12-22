// Referee A, own code. Every graceful line of every tree on n nodes (slots 0..N, N=n-1), v on slot 0.
// lo[k] = left slot of the bracket of length k. Usage: ex n [dist]
// Tests the two-bracket recipe from the definition; whether the two brackets can go one at a time;
// whether some single jump gives v a child; the "trade inside one loop" version; heights. dist=1: exact jump distance L -> step(L).
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef array<signed char,17> Ln;
int N;
int fnd(int*u,int x){while(u[x]!=x)x=u[x];return x;}
bool tree(const Ln&lo){int u[17];for(int i=0;i<=N;i++)u[i]=i;
  for(int k=1;k<=N;k++){if(lo[k]<0||lo[k]+k>N)return false;int a=fnd(u,lo[k]),b=fnd(u,lo[k]+k);if(a==b)return false;u[a]=b;}return true;}
int deg0(const Ln&lo){int d=0;for(int k=1;k<=N;k++)d+=lo[k]==0;return d;}
void root(const Ln&lo,int*par,int*pi,int*own){ // own[len]=node owning it
  for(int i=0;i<=N;i++)par[i]=-1;par[0]=0;bool ch=true;
  while(ch){ch=false;for(int k=1;k<=N;k++){int a=lo[k],b=a+k;if(par[a]>=0&&par[b]<0){par[b]=a;pi[b]=k;own[k]=b;ch=true;}else if(par[b]>=0&&par[a]<0){par[a]=b;pi[a]=k;own[k]=a;ch=true;}}}}
bool under(int*par,int y,int x){while(y){if(y==x)return true;y=par[y];}return false;}
// recipe; returns number of brackets moved; mu,a out
int step(const Ln&lo,Ln&r,int&mu,int&a){int par[17],pi[17],own[17];root(lo,par,pi,own);
  mu=1;while(par[mu]==0)mu++;a=own[mu];int x=own[a];r=lo;r[a]=0;if(under(par,a,x))return 1;
  int m=1;while(!under(par,m,x))m++;r[mu]=m-mu;return 2;}
string show(const Ln&lo){string s;for(int k=N;k;k--)s+=to_string(lo[k])+"-"+to_string(lo[k]+k)+" ";return s;}
ll dead;
ll cnt,bad,one,anyone,seqd,railno,tradebad,tradeline,degbad;int maxh;map<int,ll>railh,dh;bool dodist;string f1,f2,f3,fd;int maxd;
int rails(const Ln&s,const Ln&t,int p,int q){ // jumps of brackets p,q only
  map<pair<int,int>,int>d;queue<Ln>Q;Q.push(s);d[{s[p],s[q]}]=0;
  while(!Q.empty()){Ln c=Q.front();Q.pop();int e=d[{c[p],c[q]}];if(c==t)return e;
    for(int k:{p,q})for(int j=0;j+k<=N;j++){Ln w=c;w[k]=j;if(!d.count({w[p],w[q]})&&tree(w)){d[{w[p],w[q]}]=e+1;Q.push(w);}}}
  return -1;}
int dist(const Ln&s,const Ln&t){set<Ln>S{s};vector<Ln>F{s};for(int e=1;;e++){vector<Ln>G;for(auto&c:F)for(int k=1;k<=N;k++)for(int j=0;j+k<=N;j++)if(j!=c[k]){Ln w=c;w[k]=j;if(S.count(w)||!tree(w))continue;if(w==t)return e;S.insert(w);G.push_back(w);}if(G.empty())return -1;F=G;}}
void doline(const Ln&lo){cnt++;int d=deg0(lo);if(d==N)return;Ln r;int mu,a;int mv=step(lo,r,mu,a);
  int ch=0;for(int k=1;k<=N;k++)ch+=r[k]!=lo[k];
  if(!tree(r)||deg0(r)<=d||ch!=mv||ch>2){if(!bad++)printf("BAD %s\n",show(lo).c_str());return;}
  if(mv==1)one++;
  bool g=false;for(int k=1;k<=N&&!g;k++)if(lo[k]){Ln w=lo;w[k]=0;g=tree(w);}anyone+=g;
  if(mv==2){Ln w=lo;w[a]=0;if(tree(w))degbad++; // claim: length a first never works
    w=lo;w[mu]=r[mu];if(!tree(w)){if(!seqd++)f1=show(lo)+" -> "+show(r);
      int h=rails(lo,r,mu,a);railh[h]++;if(h<0&&!railno++)f2=show(lo)+" -> "+show(r);}else railh[2]++;
    if(dodist){int e=dist(lo,r);dh[e]++;if(e>maxd){maxd=e;fd=show(lo)+" -> "+show(r);}}}
  int h=0;Ln c=lo;while(deg0(c)<N){Ln q;int p,s;step(c,q,p,s);c=q;h++;}maxh=max(maxh,h);
  int par[17],pi[17],own[17];root(lo,par,pi,own);bool some=false;unsigned seen=0;
  for(int c=1;c<=N;c++)if(par[c]&&!(seen>>c&1)){bool ok=false;int y=c;do{seen|=1u<<y;if(!ok){int x=own[y],k=pi[y];Ln w=lo;w[y]=0;if(x==y)ok=tree(w);else for(int s:{x-k,x}){w[k]=s;if(tree(w))ok=true;}}y=pi[y];}while(y!=c);
    if(!ok){bool any=false;vector<int>z;int q=c;do{z.push_back(q);q=pi[q];}while(q!=c); // any two nodes of the loop swap lengths
      for(int p:z)for(int q:z)if(p<q)for(int s:{p-pi[q],p})for(int t:{q-pi[p],q}){Ln w=lo;w[pi[q]]=s;w[pi[p]]=t;any|=tree(w);}dead+=!any;}
    if(ok)some=true;else if(!tradebad++)f3=show(lo)+" loop at "+to_string(c);}
  if(!some)tradeline++;}
void rec(Ln&lo,int k,array<signed char,17> u){if(!k){doline(lo);return;}
  for(int j=0;j+k<=N;j++){int a=u[j],b=u[j+k];if(a==b)continue;auto w=u;for(int i=0;i<=N;i++)if(w[i]==a)w[i]=b;lo[k]=j;rec(lo,k-1,w);}}
int main(int c,char**v){N=atoi(v[1])-1;dodist=c>2;Ln lo{};array<signed char,17>u{};for(int i=0;i<=N;i++)u[i]=i;rec(lo,N,u);
  printf("n=%d lines=%lld recipe wrong=%lld | recipe moves one=%lld, some single jump gives v a child=%lld | length a first ok=%lld, not two single jumps=%lld | loops without trade=%lld (no two nodes trade at all %lld), lines without=%lld | most steps to star=%d\n",N+1,cnt,bad,one,anyone,degbad,seqd,tradebad,dead,tradeline,maxh);
  printf("  jumps of the two brackets only:");for(auto&p:railh)printf(" %d:%lld",p.first,p.second);puts("");
  if(dodist){printf("  exact jump distance:");for(auto&p:dh)printf(" %d:%lld",p.first,p.second);printf("  worst %s\n",fd.c_str());}
  if(seqd)printf("  first not-2: %s\n",f1.c_str());if(railno)printf("  first never: %s\n",f2.c_str());if(tradebad)printf("  first no trade: %s\n",f3.c_str());}
