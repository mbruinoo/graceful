// Copy of ../anyletters/common.h with letter 3 added.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
// tree of a word: letters 0,1,2,3 (3: a node that carries two leaves). Node numbering step by step.
struct Tree{ string w; int n; vector<int> side,sp; vector<vector<int>> nb; vector<array<int,2>> ed; int S[2];
 vector<int> step;
 Tree(const string&w_):w(w_){ n=0; S[0]=S[1]=0; int prev=-1;
  auto add=[&](int s,int par,int i){ int v=n++; side.push_back(s); nb.push_back({}); step.push_back(i); S[s]++; if(par>=0){ed.push_back({par,v}); nb[par].push_back(v); nb[v].push_back(par);} return v;};
  for(int i=0;i<(int)w.size();i++){ int s=i&1; int v=add(s,prev,i); sp.push_back(v); prev=v;
   if(w[i]=='1') add(1-s,v,i); if(w[i]=='2'){int m=add(1-s,v,i); add(s,m,i);} if(w[i]=='3'){int m=add(1-s,v,i); add(s,m,i); add(s,m,i);} } } };
// test from the definition: places fill both sides, sums 0..n-2 once each, ends where asked
inline bool good(const Tree&T,const vector<int>&pl,int p,int q){
 if((int)pl.size()!=T.n) return false; vector<char> a[2]; a[0].assign(T.S[0],0); a[1].assign(T.S[1],0);
 for(int v=0;v<T.n;v++){int s=T.side[v]; if(pl[v]<0||pl[v]>=T.S[s]||a[s][pl[v]]) return false; a[s][pl[v]]=1;}
 vector<char> u(T.n-1,0); for(auto&e:T.ed){int s=pl[e[0]]+pl[e[1]]; if(s<0||s>=T.n-1||u[s]) return false; u[s]=1;}
 return pl[T.sp[0]]==p && pl[T.sp.back()]==q; }
// graceful from the raw definition too (labels 0..n-1, differences 1..n-1)
inline bool graceful(const Tree&T,const vector<int>&pl){ vector<char> L(T.n,0),D(T.n,0); vector<int> l(T.n);
 for(int v=0;v<T.n;v++){ l[v]=T.side[v]==0?pl[v]:T.n-1-pl[v]; if(l[v]<0||l[v]>=T.n||L[l[v]]) return false; L[l[v]]=1;}
 for(auto&e:T.ed){int d=abs(l[e[0]]-l[e[1]]); if(d<1||D[d]) return false; D[d]=1;} return true;}
// parity with forcing. returns true if excluded.
inline bool excluded(const Tree&T,int p,int q){
 int n=T.n; vector<int> kn(n,-1); int f=T.sp[0],l=T.sp.back(); kn[f]=p; kn[l]=q; bool bad=false;
 for(int e=0;e<2;e++){ int v=e?l:f; int pv=e?q:p; if(T.nb[v].size()!=1) continue;
  for(int top=0;top<2;top++){ int d=top?T.S[T.side[v]]-1-pv:pv; if(d!=0) continue;
   // path v=x0,x1,x2..: places 0,0,1,1,2,2 as long as the last reached is a two-node
   int prev=v,cur=T.nb[v][0],k=1; while(true){ int dd=k/2; int pl=top?T.S[T.side[cur]]-1-dd:dd; if(kn[cur]>=0&&kn[cur]!=pl) bad=true; kn[cur]=pl;
     if(T.nb[cur].size()!=2) break; int nx=T.nb[cur][0]==prev?T.nb[cur][1]:T.nb[cur][0]; prev=cur; cur=nx; k++; } } }
 if(bad) return true;
 int tot=0; for(int s=0;s<2;s++){ int ut=0,uo=0; long kt=0,ka=0; for(int v=0;v<n;v++) if(T.side[v]==s){ bool two=T.nb[v].size()==2; if(kn[v]<0){ if(two)ut++; else uo++; } else { ka+=kn[v]; if(two) kt+=kn[v]; } }
  if(ut&&uo) return false; if(ut) kt+= (long)T.S[s]*(T.S[s]-1)/2-ka; tot+=kt&1; }
 return ((tot + (T.S[0]-1)*(T.S[1]-1))&1)!=0; }
inline int nodes(const string&w){int n=0; for(char c:w) n+=1+(c-'0'); return n;}
// all tail words by definition, as strings, with n nodes
inline vector<string> tailwords(int n){ vector<string> es={""}; for(int k=1;k<=3;k++){int c=1; for(int i=0;i<k;i++)c*=3; for(int x=0;x<c;x++){string s; int y=x; for(int i=0;i<k;i++){s+=char('0'+y%3); y/=3;} es.push_back(s);} }
 set<string> R; for(auto&a:es) for(auto&e:es) for(int ph=0;ph<2;ph++){ int r=n-nodes(a)-nodes(e); string b; int c=ph?0:2; int m=0; while(m<r){ b+=char('0'+c); m+=1+c; c=2-c; } if(m!=r||b.size()<4) continue; string w=a+b+e; if(w.find("000")!=string::npos) continue; R.insert(w);} return vector<string>(R.begin(),R.end()); }
