// Rooted trees on n nodes as level sequences in preorder (Beyer-Hedetniemi 1980), one per isomorphism class, in strictly decreasing lexicographic order.  Root has level 1.
#pragma once
#include <bits/stdc++.h>
typedef uint32_t u32; typedef unsigned long long U;
struct Gen{int n; signed char L[34];
 Gen(int n_):n(n_){for(int i=0;i<n;i++)L[i]=i+1;}
 bool next(){int p=n-1;while(p>0&&L[p]==2)p--;if(p<=0||L[p]<=2)return false;int q=p-1;while(L[q]!=L[p]-1)q--;for(int i=p;i<n;i++)L[i]=L[i-(p-q)];return true;}
};
static inline int deg0(const signed char*L,int n){int d=0;for(int i=1;i<n;i++)d+=L[i]==2;return d;}
static inline std::string name(const signed char*L,int n,int mark=-1){ // parentheses, [ ] at the marked node
 std::string s;std::vector<int>st;for(int i=0;i<n;i++){while((int)st.size()>=L[i]){s+=st.back()==mark?']':')';st.pop_back();}s+=i==mark?'[':'(';st.push_back(i);}
 while(st.size()){s+=st.back()==mark?']':')';st.pop_back();}return s;}
