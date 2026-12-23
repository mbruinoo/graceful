// grid.h : every line (labelling with a gap that has every arc above it) with side sizes a <= b, as a choice of one cell
// (i, s-i) for each arc sum s = 0..a+b-2 that makes a tree.  Node i < a is place i of side A, node a+j is place j of B.
// A jump moves the cell of one sum along its antidiagonal.  CAP = most edges allowed at a node.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <map>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>
#include <string>
#include <functional>
using namespace std; typedef uint64_t U; typedef uint32_t M;
struct Line{ int a,b,n; int c[32]; M ad[32]; // c[s] = A-place of the arc of sum s ; ad = neighbour masks
  void load(int A,int B,U k){ a=A;b=B;n=a+b; memset(ad,0,sizeof ad); for(int s=0;s<=n-2;s++){ c[s]=(k>>(4*s))&15; int x=c[s],y=a+s-c[s]; ad[x]|=1u<<y; ad[y]|=1u<<x; } }
  int deg(int v)const{return __builtin_popcount(ad[v]);}
  M comp(int x,int no)const{ // component of x when the edge x-no is removed
    M seen=1u<<x,fr=ad[x]&~(1u<<no); while(fr){ seen|=fr; M nx=0; while(fr){int v=__builtin_ctz(fr);fr&=fr-1; nx|=ad[v];} fr=nx&~seen; } return seen; }
  // jumps: callback(s, new A-place, x,y (old ends), x2,y2 (new ends))
  template<class F> void jumps(F f)const{ for(int s=1;s<n-2;s++){ int x=c[s],y=a+s-x; M X=comp(x,y); for(int i=max(0,s-b+1);i<=min(a-1,s);i++) if(i!=x){ int y2=a+s-i; if(((X>>i)&1)!=((X>>y2)&1)) f(s,i,x,y,i,y2);} } }
  bool leaf(int v)const{return deg(v)==1;}
  int corner(int k)const{ return k==0?0:k==1?a:k==2?a-1:n-1; } // outer A, outer B, inner A, inner B
  M cuts()const{ // ends of arcs at which the line splits cleanly into an outer and an inner piece
    M r=0; int p=-1,q=-1; int mi[33],mj[33]; mi[n-1]=mj[n-1]=99; for(int s=n-2;s>=0;s--){ mi[s]=min(c[s],mi[s+1]); mj[s]=min(s-c[s],mj[s+1]); }
    for(int m=1;m<=n-3;m++){ p=max(p,c[m-1]); q=max(q,m-1-c[m-1]); if(p+q+2!=m+1) continue; if(mi[m+1]<=p||mj[m+1]<=q) continue; r|=1u<<c[m]; r|=1u<<(a+m-c[m]); } return r; }
};
inline U setc(U k,int s,int i){ return (k&~(15ull<<(4*s)))|((U)i<<(4*s)); }
struct Enum{ int a,b,n,cap; vector<U> out; int d[32],cid[32]; void rec(int s,U k){ if(s>n-2){ out.push_back(k); return;}
    for(int i=max(0,s-b+1);i<=min(a-1,s);i++){ int y=a+s-i; if(cid[i]==cid[y]||d[i]>=cap||d[y]>=cap) continue; int sv[32]; memcpy(sv,cid,sizeof sv); int o=cid[y],w=cid[i]; bool ok=true; for(int v=0;v<n;v++) if(cid[v]==o) cid[v]=w; d[i]++;d[y]++;
      // a node whose last possible sum has passed must be attached
      for(int v=0;v<n&&ok;v++) if(!d[v]&&(v<a? v+b-1:(v-a)+a-1)<=s) ok=false;
      if(ok) rec(s+1,k|((U)i<<(4*s))); d[i]--;d[y]--; memcpy(cid,sv,sizeof sv); } }
  vector<U>& run(int A,int B,int C){ a=A;b=B;n=a+b;cap=C; out.clear(); memset(d,0,sizeof d); for(int v=0;v<n;v++)cid[v]=v; rec(0,0); sort(out.begin(),out.end()); return out; } };
