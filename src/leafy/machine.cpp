// machine.cpp : exact two-stack machine (src/closed/WRITEUP.md section 2), own code.
// stdin: one tree per line "a-b a-b ...".  For every start asked for prints Y / N (exhausted) / ? (stopped).
// Grid form: finger pair (a,b); a step at column a (parent L[a]) moves b by +1 (child on H) or -1 (child on L); mirror for rows.
// env: ROOTS=nonleaf(default)|all|maxdeg|some   MAXST=states per restart  RST=restarts (last one: no randomness if RST=0)
//      SHOW=1 prints the build   BRIEF=1 prints only failing/undecided trees and a total
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef __uint128_t u128;
struct Ty{vector<int> ch; int sz; vector<int> rem; int h;};      // remaining children (type ids, sorted), rem[i]=type after removing ch[i]
vector<Ty> ty; map<vector<int>,int> id;
int mk(vector<int> c){sort(c.begin(),c.end());auto it=id.find(c);if(it!=id.end())return it->second;
  int k=ty.size();id[c]=k;Ty t;t.ch=c;t.sz=0;t.h=0;for(int x:c){t.sz+=1+ty[x].sz;t.h=max(t.h,1+ty[x].h);}ty.push_back(t);return k;}
int rem(int t,int i){ if(ty[t].rem.empty())ty[t].rem.assign(ty[t].ch.size(),-1);
  if(ty[t].rem[i]<0){auto c=ty[t].ch;c.erase(c.begin()+i);int r=mk(c);ty[t].rem[i]=r;}return ty[t].rem[i];}
vector<vector<int>> g; int enc(int v,int p){vector<int>c;for(int w:g[v])if(w!=p)c.push_back(enc(w,v));return mk(c);}
struct H128{size_t operator()(const u128&x)const{return (u64)x^(u64)(x>>64);}};
unordered_set<u128,H128> dead; long long cap; bool stopped; mt19937_64 rng(1); bool rnd;
vector<int> S[2]; int f[2]; int left_; vector<array<int,3>> tr;
u64 mx(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
u128 key(){ u128 k[2];                                  // finished entries below the lowest open one only count down to 'left_'
  for(int s=0;s<2;s++){int lo=0,n=S[s].size();while(lo<n&&S[s][lo]==0)lo++;
    int below=min(lo,left_+1); u64 a=mx(below*1000003ULL+(f[s]-lo+100000)),b=mx(a^77);
    for(int i=lo;i<n;i++){a=mx(a*31+S[s][i]+1);b=mx(b*37+S[s][i]+7);} k[s]=((u128)a<<64)|b;}
  if(k[1]<k[0])swap(k[0],k[1]); u64 a=mx((u64)k[0]+3*(u64)k[1]),b=mx((u64)(k[0]>>64)*5+(u64)(k[1]>>64)); return((u128)a<<64)|b;}
bool go(){
  if(!left_)return true;
  {int D=(int)S[0].size()-1-f[0];                       // chain bound (WRITEUP): a new node lands D above its finger, so a chain of h open nodes costs D a link
   for(int s=0;s<2;s++)for(int i=0;i<(int)S[s].size();i++){int t=S[s][i];if(t&&(long long)max(0,i-f[s])+(long long)D*(ty[t].h-1)>left_)return false;}}
  u128 k=key(); if(dead.count(k))return false;
  if((long long)dead.size()>=cap){stopped=true;return false;}
  struct M{int s,i,mv;}; M m[256];int nm=0;
  for(int s=0;s<2;s++){int p=f[s];if(p<0||p>=(int)S[s].size())continue;int t=S[s][p];auto&c=ty[t].ch;
    for(int i=0;i<(int)c.size();i++)if(!i||c[i]!=c[i-1])for(int mv=0;mv<2;mv++)if(nm<256)m[nm++]={s,i,mv};}
  if(rnd)for(int i=nm-1;i>0;i--)swap(m[i],m[rng()%(i+1)]);
  for(int j=0;j<nm;j++){int s=m[j].s,o=1-s,p=f[s],t=S[s][p],c=ty[t].ch[m[j].i];
    int dst=m[j].mv?s:o, d=m[j].mv?-1:1; S[s][p]=rem(t,m[j].i); S[dst].push_back(c); f[o]+=d; left_--; tr.push_back({s,p,m[j].mv?-(c+1):(c+1)});
    bool r=go(); if(r)return true;
    tr.pop_back(); left_++; f[o]-=d; S[dst].pop_back(); S[s][p]=t; if(stopped)return false;}
  dead.insert(k); return false;}
char solve(int v,int n,long long mxst,int rst){int t=enc(v,-1);
  for(int r=0;r<=rst;r++){S[0]={t};S[1]={};f[0]=0;f[1]=-1;left_=n-1;dead.clear();stopped=false;tr.clear();cap=mxst;rnd=rst>0;
    if(go())return 'Y'; if(!stopped)return 'N';} return '?';}
int main(){auto E=[](const char*n,const char*d){const char*e=getenv(n);return string(e?e:d);};
  string roots=E("ROOTS","nonleaf");long long M=atoll(E("MAXST","3000000").c_str());int R=atoi(E("RST","0").c_str());bool show=E("SHOW","0")=="1",brief=E("BRIEF","0")=="1";
  mk({});string l;long long T=0,y=0,no=0,q=0,bad=0;
  while(getline(cin,l)){for(char&c:l)if(c=='-')c=' ';stringstream ss(l);int a,b,n=0;vector<pair<int,int>>ed;while(ss>>a>>b){ed.push_back({a,b});n=max(n,max(a,b)+1);}
    if(!n)continue; g.assign(n,{});for(auto&e:ed){g[e.first].push_back(e.second);g[e.second].push_back(e.first);} ty.clear();id.clear();mk({});
    int md=0;for(auto&x:g)md=max(md,(int)x.size()); string N,Q;int ok=0;T++;
    for(int v=0;v<n;v++){if(roots!="all"&&g[v].size()<2)continue;if(roots=="zero"&&v)continue;if(roots=="maxdeg"&&(int)g[v].size()<md)continue;
      if(ty.size()>2000000){ty.clear();id.clear();mk({});}
      char r=solve(v,n,M,R);if(r=='Y'){y++;ok++;}else if(r=='N'){no++;N+=" "+to_string(v);}else{q++;Q+=" "+to_string(v);}
      if(show&&r=='Y'){printf("start %d:",v);for(auto&x:tr)printf(" %c%d%c%d",x[0]?'H':'L',x[1],x[2]>0?'>':'=',ty[abs(x[2])-1].sz);puts("");}
      if(roots=="some"&&r=='Y')break;}
    if(!ok)bad++;
    if(!brief||N.size()||Q.size()){printf("n=%d yes=%d no=[%s ] ?=[%s ]",n,ok,N.c_str(),Q.c_str());if(n<=40)for(auto&e:ed)printf(" %d-%d",e.first,e.second);puts("");fflush(stdout);}
  }
  printf("trees %lld starts Y %lld N %lld ? %lld ; trees with no Y start %lld\n",T,y,no,q,bad);}
