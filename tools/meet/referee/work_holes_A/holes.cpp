// Referee A: Lemma H, H2, the k=1 & p<=t case, and two holes, from the statements.
// usage: python3 trees.py 9 | holes PMAX TMAX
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
  int PMAX=atoi(argv[1]),TMAX=atoi(argv[2]);
  string line; while(getline(cin,line)){istringstream in(line);Tree T;in>>T.n;int a,b;while(in>>a>>b)T.E.push_back({a,b});
    T.A.assign(T.n,{});for(auto&e:T.E){T.A[e.first].push_back(e.second);T.A[e.second].push_back(e.first);}
    T.par.assign(T.n,-1);T.order={0};for(size_t i=0;i<T.order.size();i++){int v=T.order[i];for(int u:T.A[v])if(u!=T.par[v]){T.par[u]=v;T.order.push_back(u);}}
    trees.push_back(T);}
  // graceful labellings of trees with t edges
  vector<vector<GL>> G(8);
  for(int i=0;i<(int)trees.size();i++){int t=trees[i].n-1; if(t>6)continue; uint64_t S=(2ULL<<t)-1,L=S&~1ULL;
    allLab(trees[i],S,L,[&](const vector<int>&g){G[t].push_back({i,g});});}
  long holes=0,glued=0,bad=0,al=0,albad=0,sharpTot=0,sharpNo=0,kbig=0;
  vector<vector<long>> reqAll(PMAX+1,vector<long>(TMAX+2)),reqHole=reqAll;
  for(int ti=0;ti<(int)trees.size();ti++){const Tree&P=trees[ti];int p=P.n-1; if(p>PMAX)continue;
    for(int t=1;t<=TMAX;t++){int N=p+t; set<pair<int,int>> have; // (v,w)
      for(int k=1;k*t<=N;k++)for(int e:{1,-1})for(int c=0;c<=N;c++){uint64_t hn,hl; if(!holeMask(N,k,e,c,t,hn,hl))continue;
        uint64_t full=(2ULL<<N)-1,S=full&~hn,L=full&~1ULL&~hl; if(!((S>>c)&1))continue;
        assert(__builtin_popcountll(S)==p+1 && __builtin_popcountll(L)==p);
        long cnt=0;
        allLab(P,S,L,[&](const vector<int>&l){
          int w=-1,v=-1;for(int u=0;u<P.n;u++){if(l[u]==c)w=u; if(l[u]==0)v=u;} assert(w>=0);
          holes++; cnt++; if(v>=0)have.insert({v,w}); if(k>=2){kbig++; assert(p>=(k-1)*t);}
          // Lemma H: every graceful g of every T' with t edges, every node of T' with g=0
          if(t<=6 && (p<=5 || cnt%7==1)) for(auto&q:G[t]){const Tree&Q=trees[q.tree]; int q0=-1;for(int y=0;y<Q.n;y++)if(q.g[y]==0)q0=y;
              vector<int> num(Q.n);for(int y=0;y<Q.n;y++)num[y]=c+e*k*q.g[y];
              vector<int> ol;vector<pair<int,int>>oE;join(l,P.E,w,Q,q0,num,ol,oE);glued++; if(!graceful(N,ol,oE))bad++;}
          // k=1: P compressed, mirrored if e=-1
          if(k==1){ vector<int> m=l; int cc=c; if(e==-1){for(int&x:m)x=N-x; cc=N-c;}
            for(int&x:m) if(x>cc+t) x-=t; else assert(x<=cc);
            bool ok=graceful(p,m,P.E) && m[w]==cc; for(auto&ed:P.E){int lo=min(m[ed.first],m[ed.second]),hi=max(m[ed.first],m[ed.second]); if(!(lo<=cc&&cc<hi))ok=false;}
            if(p<=t){al++; if(!ok)albad++;} else if(p==t+1){sharpTot++; if(!ok)sharpNo++;}
          }
        });
      }
    }
  }
  printf("Lemma H: hole labellings %ld (k>=2: %ld), wholes glued %ld, not graceful %ld\n",holes,kbig,glued,bad);
  printf("k=1, p<=t: %ld labellings, not alpha with w largest below gap: %ld\n",al,albad);
  printf("k=1, p=t+1 (sharpness): %ld labellings, not alpha: %ld\n",sharpTot,sharpNo);
  // H2
  long h2=0,h2bad=0;
  for(int ti=0;ti<(int)trees.size();ti++){const Tree&P=trees[ti];int p=P.n-1; if(p>4)continue;
    for(int t=1;t<=6;t++){int N=p+t; for(int k=1;k*t<=N;k++)for(int e:{1,-1})for(int c=0;c<=N;c++){uint64_t hn,hl; if(!holeMask(N,k,e,c,t,hn,hl))continue;
      uint64_t full=(2ULL<<N)-1,S=full&~hn,L=full&~1ULL&~hl; if(!((S>>c)&1))continue;
      vector<pair<vector<int>,int>> sols; allLab(P,S,L,[&](const vector<int>&l){if(sols.size()<3){int w=0;for(int u=0;u<P.n;u++)if(l[u]==c)w=u;sols.push_back({l,w});}});
      if(sols.empty())continue;
      for(int t2=1;t2<=t;t2++){int q=t-t2; for(const Tree&Q:trees){ if(Q.n-1!=q)continue;
        for(int k2=1;k2*t2<=t;k2++)for(int e2:{1,-1})for(int c2=0;c2<=t;c2++){uint64_t an,al_; if(!holeMask(t,k2,e2,c2,t2,an,al_))continue;
          uint64_t f2=(2ULL<<t)-1,S2=f2&~an,L2=f2&~1ULL&~al_; if(!((S2>>c2)&1)||!(S2&1))continue;
          int cnt2=0; allLab(Q,S2,L2,[&](const vector<int>&g){ if(cnt2++>=6)return; int q0=0,w2=0;for(int y=0;y<Q.n;y++){if(g[y]==0)q0=y;if(g[y]==c2)w2=y;}
            vector<int> num(Q.n);for(int y=0;y<Q.n;y++)num[y]=c+e*k*g[y];
            for(auto&s:sols){vector<int>ol,id;vector<pair<int,int>>oE;join(s.first,P.E,s.second,Q,q0,num,ol,oE,&id);
              // expected hole (k k2, c+ek c2, e e2) at w2 for t2 edges
              int K=k*k2,C=c+e*k*c2,Ee=e*e2; uint64_t bn,bl; h2++;
              if(!holeMask(N,K,Ee,C,t2,bn,bl)){h2bad++;continue;}
              uint64_t a=0,b=0; for(int x:ol)a|=1ULL<<x; for(auto&ed:oE)b|=1ULL<<abs(ol[ed.first]-ol[ed.second]);
              bool ok=a==(full&~bn)&&b==(full&~1ULL&~bl)&&__builtin_popcountll(a)==(int)ol.size()&&__builtin_popcountll(b)==(int)oE.size()&&ol[id[w2]]==C;
              if(!ok)h2bad++;}
          });
        }
      }}
    }}
  }
  printf("H2: compositions %ld, failures %ld\n",h2,h2bad);
}
