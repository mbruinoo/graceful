// Every word, by number. idx(w1)=idx(w), idx(w0)=all[n-1]+idx(w): the words of n nodes are 0..all[n]-1 (no 000).
// F[n][idx][p] = places q (bit q) found for the last step when the first step is on p. "Not found" never means "impossible".
#pragma once
#include "base.h"
#include <cstring>
#include <omp.h>
struct Tab{ int N1,N2; vector<u64> all; vector<vector<u32>> F; int st[80]; 
  Tab(int n1,int n2,int wide=4):N1(n1),N2(n2),all(120,0),F(n2+1){ vector<vector<u64>> c(120,vector<u64>(3,0)); c[0][0]=1; all[0]=1;
    for(int n=1;n<120&&n<90;n++){ c[n][0]= n>=2?all[n-2]:0; c[n][1]=c[n-1][0]; c[n][2]=c[n-1][1]; if(n==1) c[1][1]=1,c[1][2]=0; all[n]=c[n][0]+c[n][1]+c[n][2]; }
    for(int n=1;n<=N2;n++) st[n]= n<=N1?24:wide; }
  u64 app(u64 i,int n,int b)const{ return b? i : i+(n>=1?all[n-1]:0); }  // i: number of a word with n nodes; a letter is added at its end
  u64 idx(const string&w)const{ u64 i=0; int n=0; for(char c:w){ i=app(i,n,c=='1'); n+=1+(c=='1'); } return i; }
  u32* at(int n,u64 i){ return &F[n][i*st[n]]; }
  void alloc(int n){ F[n].assign(all[n]*st[n],0); } };
inline u32 rev(u32 x,int P){ // place -> depth on a side of P places
  x=((x>>1)&0x55555555)|((x&0x55555555)<<1); x=((x>>2)&0x33333333)|((x&0x33333333)<<2); x=((x>>4)&0x0F0F0F0F)|((x&0x0F0F0F0F)<<4); x=__builtin_bswap32(x); return P<=0?0: x>>(32-P); }
struct Word{ int L=0; char b[100]; int m[100]; int s0[100],s1[100]; u64 ip[100]; // prefix k = steps 0..k-1: nodes, nodes on the side of step 0, on the other, number
  u64 is[100]; const Tab*T; 
  void start(const Tab*t){ T=t; L=0; m[0]=s0[0]=s1[0]=0; ip[0]=0; }
  void push(int c){ int k=L++; b[k]=c; m[k+1]=m[k]+1+c; ip[k+1]=T->app(ip[k],m[k],c); int own=!(k&1); s0[k+1]=s0[k]+(own?1:c); s1[k+1]=s1[k]+(own?c:1); }
  void pop(){ L--; } int n()const{ return m[L]; } bool can0()const{ return L<2||b[L-1]||b[L-2]; }
  string str()const{ string s; for(int i=0;i<L;i++) s+=b[i]?'1':'0'; return s; }
  int A()const{ return s0[L]; } int G()const{ return (L&1)?s0[L]:s1[L]; }
  void suffix(){ u64 i=0; int n=0; for(int k=L-1;k>=0;k--){ i=T->app(i,n,b[k]); n+=1+b[k]; is[k]=i; } } // steps k..L-1 read backwards
};
template<class Fn> void dfs(Word&w,int n,const Fn&f){ int r=n-w.n(); if(r==0){ f(w); return; } if(r>=2){ w.push(1); dfs(w,n,f); w.pop(); } if(w.can0()){ w.push(0); dfs(w,n,f); w.pop(); } }
template<class Fn> void every(const Tab&T,int n,const Fn&f){ vector<string> S; int h=n>16?14:0; std::vector<string> st{""}; 
  while(!st.empty()){ string s=st.back(); st.pop_back(); if(nodes(s)>=h){ S.push_back(s); continue; } st.push_back(s+'1'); if(s.size()<2||s.substr(s.size()-2)!="00") st.push_back(s+'0'); }
  #pragma omp parallel for schedule(dynamic)
  for(size_t i=0;i<S.size();i++){ Word w; w.start(&T); for(char c:S[i]) w.push(c=='1'); dfs(w,n,f); } }
// joining rule over every cut: places q met with the first step on p, for p in P0..P1-1; stops when need[] is covered
inline void joins(Tab&T,Word&w,int p1,u64*got,const u64*need){ int L=w.L,n=w.n(),G=w.G(); w.suffix(); for(int p=0;p<p1;p++) got[p]=0;
  for(int k=1;k<L;k++){ int m=w.m[k],r=n-m; if(m>T.N2||r>T.N2) continue; bool z0=(k-1)%2==0; int P=z0?w.s0[k]:w.s1[k]; int Q=(z0? w.s1[L]-w.s1[k] : w.s0[L]-w.s0[k]);
    int Gx=((L-1)&1)?w.s1[k]:w.s0[k]; int Gy=G-Gx; if(Gy<=0) continue; const u32*X=T.at(m,w.ip[k]); const u32*Y=T.at(r,w.is[k]);
    int pm=std::min(p1,T.st[m]); u32 R[24]; for(int p=0;p<pm;p++) R[p]=X[p]?rev(X[p],P):0;
    int cm=std::min(Gy,T.st[r]); for(int c=0;c<cm;c++){ u32 y=Y[c]; if(y) for(int p=0;p<pm;p++) if(R[p]&y) got[p]|=1ull<<(Gx+c); }
    if(T.st[r]<Gy) for(int h=0;h<T.st[r];h++){ int c=Gy-1-h; if(c<T.st[r]) break; u32 y=Y[h]; if(!y) continue; y=rev(y,Q); for(int p=0;p<pm;p++) if(R[p]&y) got[p]|=1ull<<(Gx+c); }
    if(need){ bool d=true; for(int p=0;p<p1;p++) d&= !(need[p]&~got[p]); if(d) return; } } }
