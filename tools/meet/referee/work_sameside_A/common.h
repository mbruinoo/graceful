// Referee A, same-side caterpillar theorem. Own code, written from THEOREM.md only.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef uint32_t u32; typedef uint64_t u64;
struct Tree{ // word w; node ids: spine step i (0-based) = i ; leaf of step i = L+rank
  string w; int L,n; vector<int> step,isleaf,side,leafof; vector<vector<int>> adj; int sz[2]; int E; // E: side of interior 0s (-1 none)
  Tree(){} Tree(const string&s){ w=s; L=s.size(); n=L; leafof.assign(L,-1);
    for(int i=0;i<L;i++){step.push_back(i);isleaf.push_back(0);side.push_back(i&1);}
    adj.resize(L); for(int i=0;i+1<L;i++){adj[i].push_back(i+1);adj[i+1].push_back(i);}
    for(int i=0;i<L;i++) if(s[i]=='1'){ leafof[i]=n++; step.push_back(i); isleaf.push_back(1); side.push_back(!(i&1)); adj.push_back({i}); adj[i].push_back(n-1);}
    sz[0]=sz[1]=0; for(int x:side) sz[x]++;
    E=-1; for(int i=1;i+1<L;i++) if(s[i]=='0') E=i&1; }
};
inline bool inS(const string&s){int p=-1;for(int i=1;i+1<(int)s.size();i++)if(s[i]=='0'){if(p<0)p=i&1;else if(p!=(i&1))return false;}return true;}
inline int nn(const string&s){int k=0;for(char c:s)k+=c=='1'?2:1;return k;}
inline void genrec(int n,string&s,int par,vector<string>&out){ // all words of S with n nodes
  if(n==0){ if(inS(s)) out.push_back(s); return;}
  if(n>=2){s.push_back('1');genrec(n-2,s,par,out);s.pop_back();}
  int i=s.size(); if(i==0||n==1){s.push_back('0');genrec(n-1,s,par,out);s.pop_back();}
  else if(par<0||par==(i&1)){s.push_back('0');genrec(n-1,s,i&1,out);s.pop_back();}
}
inline vector<string> words(int n){vector<string>o;string s;genrec(n,s,-1,o);sort(o.begin(),o.end());o.erase(unique(o.begin(),o.end()),o.end());return o;}
// check from the definition of alpha-labelling on real labels
inline bool isalpha_lab(const Tree&T,const vector<int>&pl){
  vector<int> lab(T.n),seen(T.n,0),d(T.n,0);
  for(int v=0;v<T.n;v++){ if(pl[v]<0||pl[v]>=T.sz[T.side[v]])return false; lab[v]=T.side[v]==0?pl[v]:T.n-1-pl[v]; if(seen[lab[v]]++)return false;}
  int k=0; for(int a=0;a<T.n;a++)for(int b:T.adj[a])if(a<b){int x=abs(lab[a]-lab[b]); if(x<1||x>T.n-1||d[x]++)return false; k++;
     if((lab[a]<T.sz[0])==(lab[b]<T.sz[0]))return false;}
  return k==T.n-1; }
// ends: demand code q in 0..3 : bit0 parity, bit1: 0="not first 5", 1="not last 5". -1 no demand
inline u64 dmask(int size,int q){ u64 m=0; for(int p=0;p<size;p++){ if((p&1)!=(q&1))continue; if((q>>1)==0? p>=5 : p<size-5) m|=1ull<<p;} return m;}
inline bool allowed(const Tree&T,int v,int t,int qa,int qb){
  int L=T.L,R=T.sz[T.side[v]]; vector<int> known(T.n,-1); known[v]=t;
  auto dem=[&](int x)->int{ if(x==0&&T.step[v]!=0)return qa; if(x==L-1&&T.step[v]!=L-1)return qb; return -1;};
  for(int x:{0,L-1}) if(dem(x)>=0) known[x]=dem(x)&1; // parity only
  if(T.adj[v].size()==1 && (t==0||t==R-1)){
    int N=T.adj[v][0]; int ns=T.sz[T.side[N]]; known[N]= t==0?0:ns-1;
    if(dem(N)>=0 && !(dmask(ns,dem(N))>>known[N]&1)) return false;
    int p1= t==0?1:R-2, cand=-1,cnt=0;
    for(int x:T.adj[N]) if(x!=v){ if(dem(x)>=0 && !(dmask(R,dem(x))>>p1&1))continue; cnt++;cand=x;}
    if(cnt==0) return false; if(cnt==1) known[cand]=p1;
  }
  int sum=0; for(int x=0;x<T.n;x++) if(T.adj[x].size()==2){ if(known[x]<0)return true; sum+=known[x]; }
  return ((sum ^ ((T.sz[0]-1)*(T.sz[1]-1)))&1)==0; }
// tight shapes C, D, E of the text (v near the left end); mirror handled by caller
inline bool tightL(const string&w,int s,bool leaf){ int L=w.size(); auto ones=[&](int a){for(int i=a;i<L-1;i++)if(w[i]!='1')return false;return true;};
  if(L<4)return false;
  if(leaf&&s==1&&w[1]=='1'&&w[2]=='0'&&ones(3))return true;
  if(!leaf&&s==0&&w[0]=='0'&&w[1]=='0'&&ones(2))return true;
  if(leaf&&s==0&&w[0]=='1'&&ones(1))return true;
  if(leaf&&s==0&&w[0]=='1'&&w[1]=='0'&&ones(2))return true;
  return false;}
