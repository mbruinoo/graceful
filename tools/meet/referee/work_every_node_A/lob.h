// referee A, row 345: lobster words and the count mod 2, from the definitions
#pragma once
#include <bits/stdc++.h>
using namespace std;
static const int LN[4]={1,2,3,4};
struct Tree{ int n=0; vector<vector<int>> adj; vector<int> col,spine,letterOf; vector<int> idx; int sz[2]={0,0};
  int add(int par,int letter){int v=n++; adj.push_back({}); col.push_back(par<0?0:col[par]^1); letterOf.push_back(letter);
    if(par>=0){adj[v].push_back(par); adj[par].push_back(v);} return v;} };
inline Tree build(const vector<int>&w){ Tree t; int prev=-1; for(int i=0;i<(int)w.size();i++){int s=t.add(prev,i); t.spine.push_back(s); prev=s;
    if(w[i]==1) t.add(s,i);
    else if(w[i]==2){int a=t.add(s,i); t.add(a,i);}
    else if(w[i]==3){int a=t.add(s,i); t.add(a,i); t.add(a,i);} }
  t.idx.assign(t.n,0); for(int v=0;v<t.n;v++) t.idx[v]=t.sz[t.col[v]]++; return t; }
struct End{int val; bool top;};
// excluded: brute force on the tree, forced nodes from the two ends
inline bool excluded(const int*w,int L,End a,End b){
  static const int NM=40000; static int col[NM],deg[NM],par2[NM][4],known[NM]; int n=0; static int spine[NM]; if(4*L>NM){fprintf(stderr,"too long\n"); exit(1);}
  auto add=[&](int p){int v=n++; deg[v]=0; known[v]=-1; col[v]=p<0?0:col[p]^1; if(p>=0){par2[v][deg[v]++]=p; par2[p][deg[p]++]=v;} return v;};
  int prev=-1; for(int i=0;i<L;i++){int s=add(prev); spine[i]=s; prev=s;
    if(w[i]==1) add(s); else if(w[i]==2){int x=add(s); add(x);} else if(w[i]==3){int x=add(s); add(x); add(x);} }
  int S[2]={0,0}; for(int v=0;v<n;v++) S[col[v]]++;
  auto force=[&](int v,End e,int nbrSpine){ int c=col[v]; int pl=e.top?S[c]-1-e.val:e.val; known[v]=pl;
    if(deg[v]!=1) return; int ext=-1; if(pl==0) ext=0; else if(pl==S[c]-1) ext=1; if(ext<0) return;
    int u=par2[v][0]; int cu=col[u]; known[u]= ext?S[cu]-1:0;
    if(deg[u]==2){int x=par2[u][0]==v?par2[u][1]:par2[u][0]; known[x]= ext?S[col[x]]-2:1;} };
  force(spine[0],a,0); force(spine[L-1],b,0);
  long total=0;
  for(int c=0;c<2;c++){ bool allTwo=true,allOdd=true; long st=0,so=0;
    for(int v=0;v<n;v++) if(col[v]==c){ if(deg[v]==2){ if(known[v]<0) allTwo=false; else st+=known[v]; } else { if(known[v]<0) allOdd=false; else so+=known[v]; } }
    if(allTwo) total+=st; else if(allOdd) total+=(long)S[c]*(S[c]-1)/2-so; else return false; }
  long A=S[0],C=S[1]; return ((total-(A-1)*(C-1))&1)!=0; }
