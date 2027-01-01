// Referee A: two holes. usage: python3 trees.py 9 | two PMAX TM
#include <bits/stdc++.h>
using namespace std;
struct Tree{int n; vector<pair<int,int>> E; vector<vector<int>> A; vector<int> order,par;};
vector<Tree> trees;
// all labellings of P with number set S (size n) and length set L (size n-1)
static void rec(const Tree&P,int i,vector<int>&lab,uint64_t usedN,uint64_t usedL,uint64_t S,uint64_t L,const function<void(const vector<int>&)>&f){
  if(i==P.n){f(lab);return;}
  int v=P.order[i]; uint64_t m=S&~usedN;
  while(m){int x=__builtin_ctzll(m); m&=m-1; uint64_t ul=usedL;
    if(i){int d=abs(x-lab[P.par[v]]); if(!((L>>d)&1)||((usedL>>d)&1)) continue; ul|=1ULL<<d;}
    lab[v]=x; rec(P,i+1,lab,usedN|(1ULL<<x),ul,S,L,f);}
}
static void allLab(const Tree&P,uint64_t S,uint64_t L,const function<void(const vector<int>&)>&f){
  vector<int> lab(P.n); rec(P,0,lab,0,0,S,L,f);}
// hole as number/length masks; false if it does not fit in range
static bool holeMask(int N,int k,int e,int c,int t,uint64_t&hn,uint64_t&hl){
  hn=hl=0; for(int x=1;x<=t;x++){int a=c+e*k*x; if(a<0||a>N||k*x>N) return false; hn|=1ULL<<a; hl|=1ULL<<(k*x);} return true;}
static bool graceful(int edges,const vector<int>&lab,const vector<pair<int,int>>&E){
  if((int)lab.size()!=edges+1||(int)E.size()!=edges) return false;
  uint64_t a=0,b=0; for(int x:lab){if(x<0||x>edges||((a>>x)&1))return false;a|=1ULL<<x;}
  for(auto&p:E){int d=abs(lab[p.first]-lab[p.second]); if(d<1||((b>>d)&1))return false;b|=1ULL<<d;} return true;}
// join Q to P: Q node q0 identified with P node w; other Q nodes appended with numbers qnum
static void join(const vector<int>&pl,const vector<pair<int,int>>&pE,int w,const Tree&Q,int q0,const vector<int>&qnum,vector<int>&ol,vector<pair<int,int>>&oE,vector<int>*mp=nullptr){
  ol=pl;oE=pE; vector<int> id(Q.n); for(int y=0;y<Q.n;y++){ if(y==q0){id[y]=w; assert(qnum[y]==pl[w]);} else {id[y]=ol.size();ol.push_back(qnum[y]);} }
  for(auto&e:Q.E) oE.push_back({id[e.first],id[e.second]}); if(mp)*mp=id;}
struct GL{int tree; vector<int> g;};

int main(int argc,char**argv){
  int PMAX=atoi(argv[1]),TM=atoi(argv[2]);
  string line; while(getline(cin,line)){istringstream in(line);Tree T;in>>T.n;int a,b;while(in>>a>>b)T.E.push_back({a,b});
    T.A.assign(T.n,{});for(auto&e:T.E){T.A[e.first].push_back(e.second);T.A[e.second].push_back(e.first);}
    T.par.assign(T.n,-1);T.order={0};for(size_t i=0;i<T.order.size();i++){int v=T.order[i];for(int u:T.A[v])if(u!=T.par[v]){T.par[u]=v;T.order.push_back(u);}}
    trees.push_back(T);}
  vector<vector<GL>> G(TM+1);
  for(int i=0;i<(int)trees.size();i++){int t=trees[i].n-1; if(t>TM)continue; uint64_t S=(2ULL<<t)-1,L=S&~1ULL;
    allLab(trees[i],S,L,[&](const vector<int>&g){G[t].push_back({i,g});});}
  for(int t1=1;t1<=TM;t1++)for(int t2=t1;t2<=TM;t2++){ long sols=0,below=0,glued=0,bad=0,same=0; int minp=99;
    for(const Tree&P:trees){int p=P.n-1; if(p>PMAX)continue; int N=p+t1+t2;
      for(int k1=1;k1*t1<=N;k1++)for(int k2=1;k2*t2<=N;k2++)for(int e1:{1,-1})for(int e2:{1,-1})for(int c1=0;c1<=N;c1++){uint64_t n1,l1;if(!holeMask(N,k1,e1,c1,t1,n1,l1))continue;
        for(int c2=0;c2<=N;c2++){uint64_t n2,l2;if(!holeMask(N,k2,e2,c2,t2,n2,l2))continue;
          uint64_t full=(2ULL<<N)-1,S=full&~(n1|n2),L=full&~1ULL&~(l1|l2);
          if(__builtin_popcountll(S)!=p+1||__builtin_popcountll(L)!=p||!((S>>c1)&1)||!((S>>c2)&1))continue;
          int cnt=0;
          allLab(P,S,L,[&](const vector<int>&l){ sols++; cnt++; minp=min(minp,p); if(p<t1*t2-max(t1,t2))below++; if(c1==c2)same++;
            if(cnt%11!=1)return;
            int w1=0,w2=0;for(int u=0;u<P.n;u++){if(l[u]==c1)w1=u;if(l[u]==c2)w2=u;}
            for(auto&q:G[t1])for(auto&r:G[t2]){const Tree&Q=trees[q.tree],&R=trees[r.tree];int q0=0,r0=0;
              vector<int>a(Q.n),b(R.n);for(int y=0;y<Q.n;y++){if(!q.g[y])q0=y;a[y]=c1+e1*k1*q.g[y];}for(int y=0;y<R.n;y++){if(!r.g[y])r0=y;b[y]=c2+e2*k2*r.g[y];}
              vector<int>ol,o2;vector<pair<int,int>>oE,E2;join(l,P.E,w1,Q,q0,a,ol,oE);join(ol,oE,w2,R,r0,b,o2,E2);glued++;if(!graceful(N,o2,E2))bad++;}
          });
        }}
    }
    printf("t=%d,%d: bound %d, labellings %ld (joints on one number %ld), smallest p seen %d, below bound %ld, wholes %ld, not graceful %ld\n",t1,t2,t1*t2-t2,sols,same,minp,below,glued,bad);fflush(stdout);
  }
}
