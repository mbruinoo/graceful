// Reader B's second program for steps 2 (the cut) and 3 (the base, 22 to 43 nodes) of ENDS11.  Uses lab.h only.
//   ./cut2 cut QTOP                 every pi, p<=4, 10<=q<=QTOP (and (4,8), pi=0): every beginning is covered by a piece of <=4 letters
//   ./cut2 base NLO NHI PARTS PART  every word with NLO..NHI nodes, every p<=4 and q>=10 (and (4,8), pi=0): a whole labelling
#include "lab.h"
static int nodesOf(const vector<int>&w){int n=0;for(int l:w)n+=WT[l];return n;}
static bool inD(int a,int b){return min(a,b)<=4&&!(min(a,b)==0&&max(a,b)<5);}
static string name(const vector<int>&w){string s;for(int l:w)s+=LET[l];return s;}
struct Info{G g;int f,l;Info(const vector<int>&w){auto p=g.word(w,0);f=p.first;l=p.second;}};
// labelling of the whole word, first spine node on a, last on b (from 0); empty if not found
static map<tuple<vector<int>,int,int,long>,vector<int>>dmemo; // the effort is part of the key: a quick failure is not a "no"
static vector<int> direct(const vector<int>&w,int a,int b,long lim,int tries){auto k=make_tuple(w,a,b,lim);auto it=dmemo.find(k);if(it!=dmemo.end())return it->second;
  Info I(w);Lab L(I.g);vector<int>res;if(a>=0&&b>=0&&a<L.M[I.g.col[I.f]]&&b<L.M[I.g.col[I.l]]&&!(I.f!=I.l&&I.g.col[I.f]==I.g.col[I.l]&&a==b)&&!(I.f==I.l&&a!=b))
    if(L.run({{I.f,a},{I.l,b}},lim,tries)==1&&verify(I.g,L.pos)&&L.pos[I.f]==a&&L.pos[I.l]==b)res=L.pos;
  dmemo[k]=res;return res;}
// is there a piece x (labelled, last spine node d below its top) that leaves a pair of D for the rest?  d returned.
static int cutWith(const vector<int>&x,int pi,int p,int q,int m,vector<int>*lx){
  Info I(x);int cnt[2]={I.g.count(0),I.g.count(1)};int gg=cnt[pi],Q=q-gg;if(Q<0||p>=cnt[0])return -1;int cl=I.g.col[I.l];
  for(int d=0;d<=9&&d<cnt[cl];d++){if((m&1)==pi&&d==Q)continue;if(!inD(d,Q))continue;vector<int>f=direct(x,p,cnt[cl]-1-d,3000,20);if(!f.empty()){if(lx)*lx=f;return d;}}
  return -1;}
int main(int argc,char**argv){string mode=argv[1];
  if(mode=="cut"){int QT=atoi(argv[2]);long seen=0,open=0;int longest=0;
    auto run=[&](int pi,int p,int q){function<void(vector<int>&)>go=[&](vector<int>&x){seen++;if(cutWith(x,pi,p,q,x.size(),0)>=0){longest=max(longest,nodesOf(x));return;}
        if(x.size()>=4){open++;printf("OPEN pi=%d p=%d q=%d beginning %s\n",pi,p,q,name(x).c_str());return;}for(int l=0;l<4;l++){x.push_back(l);go(x);x.pop_back();}};
      for(int l=0;l<4;l++){vector<int>x{l};go(x);}};
    for(int pi=0;pi<2;pi++)for(int p=0;p<5;p++)for(int q=10;q<=QT;q++)run(pi,p,q);
    run(0,4,8);
    printf("cut2: q 10..%d and (4,8): beginnings visited %ld, open %ld, longest piece used %d nodes\n",QT,seen,open,longest);return open!=0;}
  int lo=atoi(argv[2]),hi=atoi(argv[3]),P=atoi(argv[4]),K=atoi(argv[5]);
  vector<vector<int>>W;vector<int>w;function<void(int)>go=[&](int n){if(n>=lo)W.push_back(w);for(int l=0;l<4;l++)if(n+WT[l]<=hi){w.push_back(l);go(n+WT[l]);w.pop_back();}};go(0);
  long good=0,miss=0,words=0,byCut=0,byDirect=0;time_t t0=time(0);
  for(size_t i=K;i<W.size();i+=P){const vector<int>&w=W[i];Info I(w);words++;int pi=(w.size()-1)&1;int A=I.g.count(I.g.col[I.f]),B=I.g.count(I.g.col[I.l]);
    vector<pair<int,int>>pairs;for(int p=0;p<5&&p<A;p++)for(int q=10;q<B;q++)pairs.push_back({p,q});if(pi==0&&A>4&&B>8)pairs.push_back({4,8});
    for(auto&pq:pairs){int p=pq.first,q=pq.second;vector<int>f;
      for(int m=1;m<=4&&m<(int)w.size()&&f.empty();m++){vector<int>x(w.begin(),w.begin()+m),y(w.begin()+m,w.end());vector<int>lx;int d=cutWith(x,pi,p,q,m,&lx);if(d<0)continue;
        Info X(x),Y(y);int Q=q-X.g.count(pi);vector<int>ly=direct(y,d,Q,4000,4);if(ly.empty())continue;
        f=lx;for(int v=0;v<Y.g.n;v++)f.push_back(ly[v]+X.g.count(Y.g.col[v]^(m&1)));byCut++;}
      if(f.empty()){f=direct(w,p,q,20000,200);if(!f.empty())byDirect++;}
      if(!f.empty()&&verify(I.g,f)&&f[I.f]==p&&f[I.l]==q)good++;else{miss++;printf("MISS %s p=%d q=%d\n",name(w).c_str(),p,q);fflush(stdout);}}
    if(dmemo.size()>2000000)dmemo.clear();}
  printf("base2 %d..%d part %d/%d: %zu words in all, %ld here, %ld built and checked (%ld by a cut, %ld whole), %ld missed, %lds\n",lo,hi,K,P,W.size(),words,good,byCut,byDirect,miss,(long)(time(0)-t0));return miss!=0;}
