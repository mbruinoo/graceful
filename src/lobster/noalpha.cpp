// noalpha.cpp: all lobster words (letters 0..3) to N nodes with no alpha-labelling at all, and whether the tree has a perfect matching.  usage: noalpha N [no000 from size]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
#include "solve.h"
static bool pm(const Tree&t){vector<char> u(t.n,0);vector<int> d=t.deg;int left=t.n;for(bool ch=true;ch;){ch=false;for(int x=0;x<t.n;x++)if(!u[x]&&d[x]==1){int y=-1;for(int z:t.ad[x])if(!u[z])y=z;if(y<0)return false;u[x]=u[y]=1;left-=2;for(int z:t.ad[y])d[z]--;d[x]=0;ch=true;break;}}return left==0;}
int main(int c,char**v){int N=atoi(v[1]);mt19937 r(1);vector<string> cur{""};map<int,vector<string>> by;function<void(string,int)> go=[&](string w,int n){if(n>=4){string b(w.rbegin(),w.rend());if(w<=b&&w[0]=='0'&&w.back()=='0')by[n].push_back(w);}for(int l=0;l<4;l++){int m=l==3?4:1+l;if(w.empty()&&l)continue;if(n+m<=N)go(w+char('0'+l),n+m);}};go("",0);
 for(auto&x:by){long k=0,p=0;for(auto&w:x.second){Tree t(w);k++;p+=pm(t);int z=solve(t,Demand(),r,200000000ull);if(z!=1){printf("%s %d %s perfect matching: %s\n",z?"open":"none",x.first,w.c_str(),pm(t)?"yes":"no");}}printf("n=%d words %ld with a perfect matching %ld\n",x.first,k,p);fflush(stdout);}}
