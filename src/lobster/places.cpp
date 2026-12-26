// places.cpp: which node takes which place, for lobster words. Reads words (one per line) on stdin.
// Pieces to B0 nodes: every alpha-labelling listed. Longer: joining rule over all cuts of the word, then search for what is missing.
// Prints for each word the pairs (node, place) that parity and balance allow and that are impossible (I) or not found (O),
// and for the two spine ends the joint demands with one end on 0 or 1 and the other on >= Q0, and those with both ends inner.
// usage: places [B0=10] [budget=200000] [Q0=4] [nodes=1] < words
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "solve.h"
struct All{const Tree&t;Solver s;function<void(const vector<int>&)> f;static mt19937&r0(){static thread_local mt19937 r(1);return r;}
 All(const Tree&t):t(t),s(t,r0(),~0ull){}
 void rec(int lo,int hi){while(lo<=hi&&s.res[lo])lo++;if(lo>hi){f(s.pl);return;}vector<array<int,3>> o;s.opts(lo,o);vector<int> un;for(auto&e:o){bool ok=e[2]<0?s.put(e[0],e[1],un,lo,hi):s.put(e[0],e[1],un,lo,hi)&&s.put(e[2],lo-e[1],un,lo,hi);if(ok&&s.res[lo])rec(lo,hi);s.undo(un);}}};
typedef vector<vector<U>> M2; // [p][q] -> mask of t   (pairs: mask 1)
struct Pc{int n;M2 S;vector<M2> V;}; // V per node of the piece (order of Tree)
static map<string,Pc> memo;static mutex mm;
static const Pc& small(const string&w){{lock_guard<mutex> l(mm);auto it=memo.find(w);if(it!=memo.end())return it->second;}
 Tree g(w);Pc c;c.n=g.n;int A=g.sz[0],B=g.sz[(w.size()-1)&1],f=g.sp[0],e=g.sp.back();c.S.assign(A,vector<U>(B,0));c.V.assign(g.n,c.S);
 auto hit=[&](const vector<int>&pl){int p=pl[f],q=pl[e];c.S[p][q]=1;for(int v=0;v<g.n;v++){c.V[v][p][q]|=1ull<<pl[v];if(g.twin[v]>=0){c.V[v][p][q]|=1ull<<pl[g.twin[v]];c.V[g.twin[v]][p][q]|=1ull<<pl[v];}}};
 if(g.n==1){vector<int> z(1,0);hit(z);}else{All a(g);a.f=hit;a.rec(0,g.n-2);}
 lock_guard<mutex> l(mm);return memo.emplace(w,c).first->second;}
static U rv(U x,int n){U r=0;for(int i=0;i<n;i++)if(x>>i&1)r|=1ull<<(n-1-i);return r;}
int main(int c,char**v){int B0=c>1?atoi(v[1]):10;U bud=c>2?atoll(v[2]):200000;int Q0=c>3?atoi(v[3]):4;int nodes=c>4?atoi(v[4]):1;vector<string> W;string s;while(cin>>s)W.push_back(s);atomic<int> nx(0);mutex mu;atomic<long> cN(0),cNj(0),cNs(0),cE(0),cEj(0),cEs(0),cI(0),cIj(0),cIs(0);
 auto work=[&](int th){mt19937 rng(th+5);for(;;){int id=nx++;if(id>=(int)W.size())return;const string&w=W[id];Tree g(w);int L=w.size(),n=g.n;vector<int> pre(L+1,0);vector<array<int,2>> cs(L+1,array<int,2>{0,0});for(int i=0;i<L;i++){Tree h(w.substr(i,1));pre[i+1]=pre[i]+h.n;cs[i+1]=cs[i];cs[i+1][i&1]+=h.sz[0];cs[i+1][(i&1)^1]+=h.sz[1];}
  // S[i][j] for steps i..j-1
  vector<vector<M2>> S(L+1,vector<M2>(L+1));auto dim=[&](int i,int j,int k){return cs[j][k]-cs[i][k];};
  for(int len=1;len<=L;len++)for(int i=0;i+len<=L;i++){int j=i+len;if(pre[j]-pre[i]<=B0||len==1){S[i][j]=small(w.substr(i,len)).S;continue;}int A=dim(i,j,i&1),B=dim(i,j,(j-1)&1);M2 R(A,vector<U>(B,0));
    for(int k=i+1;k<j;k++){int P=dim(i,k,(k-1)&1),Gx=dim(i,k,(j-1)&1);auto&X=S[i][k];auto&Y=S[k][j];for(int p=0;p<(int)X.size();p++)for(int a=0;a<P;a++)if(X[p][a]&&P-1-a<(int)Y.size())for(int q=0;q<(int)Y[0].size();q++)if(Y[P-1-a][q])R[p][q+Gx]=1;}
    for(int p=0;p<A;p++)for(int q=0;q<B;q++)if(R[p][q])R[A-1-p][B-1-q]=1;S[i][j]=R;}
  string out;char b[200];int la=(L-1)&1,A=g.sz[0],B=g.sz[la];auto&F=S[0][L];
  for(int p=0;p<A;p++)for(int q=0;q<B;q++){if(la==0&&p==q)continue;bool e1=(p<=1&&q>=Q0)||(q<=1&&p>=Q0),in=min(p,A-1-p)>=2&&min(q,B-1-q)>=2;if(!e1&&!in)continue;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);if(!g.allowed(d))continue;if(e1)cE++;else cI++;if(F[p][q]){if(e1)cEj++;else cIj++;continue;}if(bud==0)continue;int z=solve(g,d,rng,bud);if(z==1){if(e1)cEs++;else cIs++;F[p][q]=1;F[A-1-p][B-1-q]=1;}else{sprintf(b,"%c ends %s %d (%d,%d) of (%d,%d) %s\n",z?'O':'I',w.c_str(),n,p,q,A,B,e1?"E":"in");out+=b;}}
  if(nodes){int x=0;for(int st=0;st<L;st++){int cnt=pre[st+1]-pre[st];for(int o=0;o<cnt;o++,x++){int sv=g.side[x];
    // T[i][j] for i<=st<j ; masks over places of side of x inside the piece
    vector<vector<M2>> T(st+1,vector<M2>(L+1));for(int len=1;len<=L;len++)for(int i=max(0,st-len+1);i<=st&&i+len<=L;i++){int j=i+len;if(pre[j]-pre[i]<=B0||len==1){T[i][j]=small(w.substr(i,len)).V[pre[st]-pre[i]+o];continue;}
      int A=dim(i,j,i&1),B=dim(i,j,(j-1)&1),N=dim(i,j,sv);M2 R(A,vector<U>(B,0));
      for(int k=i+1;k<j;k++){int P=dim(i,k,(k-1)&1),Gx=dim(i,k,(j-1)&1);if(k>st){auto&X=T[i][k];auto&Y=S[k][j];for(int p=0;p<(int)X.size();p++)for(int a=0;a<P;a++)if(X[p][a]&&P-1-a<(int)Y.size())for(int q=0;q<(int)Y[0].size();q++)if(Y[P-1-a][q])R[p][q+Gx]|=X[p][a];}
       else{int sh=dim(i,k,sv);auto&X=S[i][k];auto&Y=T[k][j];for(int p=0;p<(int)X.size();p++)for(int a=0;a<P;a++)if(X[p][a]&&P-1-a<(int)Y.size())for(int q=0;q<(int)Y[0].size();q++)if(Y[P-1-a][q])R[p][q+Gx]|=Y[P-1-a][q]<<sh;}}
      for(int p=0;p<=(A-1)/2;p++)for(int q=0;q<B;q++){U z=R[p][q]|rv(R[A-1-p][B-1-q],N);R[p][q]=z;R[A-1-p][B-1-q]|=rv(z,N);}T[i][j]=R;}
    U all=0;for(auto&r:T[0][L])for(U z:r)all|=z;int N=g.sz[sv];all|=rv(all,N);for(int t=0;t<(N+1)/2;t++){Demand d;d.add(x,t);if(!g.allowed(d))continue;cN++;if(all>>t&1){cNj++;continue;}if(!bud)continue;int z=solve(g,d,rng,bud);if(z==1)cNs++;else{sprintf(b,"%c node %s %d step %d offset %d deg %d place %d of %d\n",z?'O':'I',w.c_str(),n,st,o,g.deg[x],t,N);out+=b;}}}}}
  if(out.size()){lock_guard<mutex> l(mu);fputs(out.c_str(),stdout);}}};
 vector<thread> h;for(int k=0;k<4;k++)h.emplace_back(work,k);for(auto&x:h)x.join();
 printf("words=%zu | node-place asked %ld joined %ld searched %ld missing %ld | end 0/1, other >=%d: asked %ld joined %ld searched %ld missing %ld | both inner: asked %ld joined %ld searched %ld missing %ld\n",W.size(),(long)cN,(long)cNj,(long)cNs,cN-cNj-cNs,Q0,(long)cE,(long)cEj,(long)cEs,cE-cEj-cEs,(long)cI,(long)cIj,(long)cIs,cI-cIj-cIs);}
