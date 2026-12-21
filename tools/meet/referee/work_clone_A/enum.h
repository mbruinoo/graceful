// all graceful lines, v on slot 0, of a tree given by its inner dots (parent, number of leaves). Inner dots placed first, leaves filled longest missing length first.
#pragma once
#include "gl.h"
struct Tree{vector<int> par,lf;}; // inner dot 0 = v, par[i]<i ; lf[i] leaves
inline Tree star(int j,int L,vector<int> st){Tree t;t.par={-1};t.lf={j};for(int i=0;i<L;i++){t.par.push_back(i);t.lf.push_back(0);}for(int a:st){t.par.push_back(L);t.lf.push_back(a);}return t;}
inline Tree hook(int j,int L,int a,int b){Tree t=star(j,L,{a,1});t.par.push_back(L+2);t.lf.push_back(b);return t;} // A = L+1, d = L+2, B = L+3
struct Enum{Tree t;int m,k;vector<int> at,cap;vector<char> us,ln;Line cur;function<void(const Line&,const vector<int>&)> cb;
 Enum(const Tree&T):t(T){k=t.par.size();m=k;for(int x:t.lf)m+=x;at.assign(k,-1);cap=t.lf;us.assign(m,0);ln.assign(m,0);}
 void fill(int d){while(d&&ln[d])d--;if(!d){cb(cur,at);return;}for(int i=0;i<k;i++)if(cap[i])for(int s:{at[i]-d,at[i]+d})if(s>=0&&s<m&&!us[s]){us[s]=1;cap[i]--;cur.push_back({s,at[i]});fill(d-1);cur.pop_back();us[s]=0;cap[i]++;}}
 void place(int i){if(i==k){fill(m-1);return;}int p=at[t.par[i]];for(int s=1;s<m;s++){int d=abs(s-p);if(us[s]||!d||ln[d])continue;us[s]=ln[d]=1;at[i]=s;cur.push_back({p,s});place(i+1);cur.pop_back();us[s]=ln[d]=0;}}
 void run(){us[0]=1;at[0]=0;place(1);}};
