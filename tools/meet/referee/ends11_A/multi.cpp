// [N0=22] THR=4 ./walk ALPHA pi p q LIM TRIES all : the folded walk for one requested pair; pi = (letters - 1) mod 2.  Words u1..uk [c] vk..v1; blocks of 1..3 letter pairs
// (tool 1) from a pair in K back into K; at the end the remaining middle is labelled directly.
#include "../../../../src/cubic3/ends11/block.h"
#include <shared_mutex>
static int R=getenv("RR")?atoi(getenv("RR")):5;static int THR=getenv("THR")?atoi(getenv("THR")):64;
typedef unsigned long long M;
struct St{M r0,r1,r2;short l1,l2;short n,len;int par;};
int main(int argc,char**argv){string al=argv[1];int pi=atoi(argv[2]),P0=atoi(argv[3]),Q0=atoi(argv[4]);int na=al.size(),NP=na*na;int N0=getenv("N0")?atoi(getenv("N0")):22;long LIM=argc>5?atol(argv[5]):1200;int TRI=argc>6?atoi(argv[6]):2;
  vector<pair<int,int>>K={{1,2},{2,1},{0,5},{5,0},{2,3},{3,2},{1,4},{4,1},{3,4},{4,3}};
  if(argc>7){K.clear();for(int a=0;a<=R;a++)for(int b=0;b<=R;b++)if(!(min(a,b)==0&&max(a,b)<5)&&(pi==1||a!=b))K.push_back({a,b});}
  vector<pair<int,int>>U=K;U.push_back({P0,Q0});int nk=K.size();M KM=(1ull<<nk)-1,SB=1ull<<nk;
  shared_mutex mu;unordered_map<string,pair<M,M>>memo;/* asked, yes */ unordered_map<string,char>acc;atomic<long>nsolve{0},ntry{0},ndirect{0};
  auto exits=[&](int k,const string&x,const string&y,M want)->M{string key=to_string(k)+x+"|"+y;pair<M,M>v{0,0};{shared_lock<shared_mutex>g(mu);auto it=memo.find(key);if(it!=memo.end())v=it->second;}
    M need=want&~v.first;if(!need)return v.second&want;Block B(x,y,pi);M got=0,asked=need;int P=U[k].first,Q=U[k].second;
    for(int i=0;i<nk;i++){if(!(need>>i&1)||(got>>i&1))continue;int a=K[i].first,b=K[i].second;nsolve++;
      if(B.solve(P,Q,a+1,b,LIM,TRI)==1||B.solve(P,Q,a,b+1,LIM,TRI)==1)got|=1ull<<i;}
    {unique_lock<shared_mutex>g(mu);auto&e=memo[key];e.first|=asked;e.second|=got;return e.second&want;}};
  auto closes=[&](int k,const string&z)->bool{string key=to_string(k)+z;{shared_lock<shared_mutex>g(mu);auto it=acc.find(key);if(it!=acc.end())return it->second;}
    Tree t(z,false);Search s(t);int P=U[k].first,Q=U[k].second;bool ok=false;int B=t.N[t.col[t.last]],A=t.N[t.col[t.first]];
    if(P<A&&Q<B&&(t.col[t.last])==pi&&!(t.first==t.last)){for(int r=0;r<(k==nk?400:4)&&!ok;r++){int res=s.run(P,B-1-Q,1000+20L*t.n,1,r);ok=res==1;if(res==0)break;}}
    unique_lock<shared_mutex>g(mu);acc[key]=ok;return ok;};
  auto X=[&](int l){return al[l/na];};auto Y=[&](int l){return al[l%na];};
  unordered_set<string>ban;
  for(int ai=8;ai+1<argc;ai+=2){P0=atoi(argv[ai]);Q0=atoi(argv[ai+1]);U.back()={P0,Q0};
  {string pre=to_string(nk);auto old=[&](const string&k){return k.size()>pre.size()&&!k.compare(0,pre.size(),pre)&&!isdigit(k[pre.size()]);};for(auto it=memo.begin();it!=memo.end();)if(old(it->first))it=memo.erase(it);else++it;for(auto it=acc.begin();it!=acc.end();)if(old(it->first))it=acc.erase(it);else++it;}
  time_t tp=time(0);nsolve=0;ndirect=0;
  for(int round=0;;round++){long nbad=0;
  vector<St>Z;unordered_map<int,vector<int>>kept;St s0{0,0,SB,-1,-1,0,0,-1};Z.push_back(s0);vector<string>ref;long followed=0;
  auto wordof=[&](int i){string f,b;while(Z[i].par>=0){f+=X(Z[i].l2);b+=Y(Z[i].l2);i=Z[i].par;}reverse(f.begin(),f.end());return make_pair(f,b);};
  vector<int>cent;if(pi==0)for(int i=0;i<na;i++)cent.push_back(i);else cent.push_back(-1);
  size_t head=0;time_t t0=time(0),tl=t0;long stored_uncovering=0;
  // acceptance of a state (a function of the state alone, monotone in r0,r1,r2)
  auto accepts=[&](const St&s)->bool{for(int c:cent){int nw=s.n+(c<0?0:WT[lid(al[c])]);if(nw<N0)continue;string mid=c<0?"":string(1,al[c]);bool ok=false;
      for(int j=0;j<=2&&!ok;j++){M R_=j==0?s.r2:j==1?s.r1:s.r0;if(!R_)continue;if(j>=1&&s.l2<0)continue;if(j>=2&&s.l1<0)continue;
        string z=mid;if(j>=1)z=string(1,X(s.l2))+z+string(1,Y(s.l2));if(j>=2)z=string(1,X(s.l1))+z+string(1,Y(s.l1));if(z.size()<2)continue;
        for(M m=R_;m&&!ok;m&=m-1)ok=closes(__builtin_ctzll(m),z);}
      if(!ok)return false;}return true;};
  auto path=[&](int i){auto w=wordof(i);return w.first+"|"+w.second;};
  auto keyof=[&](const St&q){return (long)(q.l1+1)*(NP+1)+q.l2+1;};
  auto covered=[&](const St&q){if(q.len<4)return false;auto it=kept.find(keyof(q));if(it==kept.end())return false;
    for(int j:it->second){const St&o=Z[j];if(!(o.r0&~q.r0)&&!(o.r1&~q.r1)&&!(o.r2&~q.r2)&&o.n>=q.n)return true;}return false;};
  while(head<Z.size()&&ref.size()<200&&Z.size()<4000000&&time(0)-tp<1500){size_t end=min(Z.size(),head+500);
    vector<vector<pair<St,int>>>out(4);atomic<size_t>nx{head};vector<thread>th;
    for(int t=0;t<4;t++)th.emplace_back([&,t]{size_t i;while((i=nx++)<end){const St s=Z[i];
        for(int l=0;l<NP;l++){M want=KM,got=0;
          for(M m=s.r2;m&&(want&~got);m&=m-1)got|=exits(__builtin_ctzll(m),string(1,X(l)),string(1,Y(l)),want&~got);
          if(s.l2>=0&&(want&~got)){string x{X(s.l2),X(l)},y{Y(l),Y(s.l2)};for(M m=s.r1;m&&(want&~got);m&=m-1)got|=exits(__builtin_ctzll(m),x,y,want&~got);}
          if(s.l1>=0&&(want&~got)&&__builtin_popcountll(got)<THR){string x{X(s.l1),X(s.l2),X(l)},y{Y(l),Y(s.l2),Y(s.l1)};for(M m=s.r0;m&&(want&~got);m&=m-1)got|=exits(__builtin_ctzll(m),x,y,want&~got);}
          St q{s.r1,s.r2,got,s.l2,(short)l,(short)min(100,s.n+WT[lid(X(l))]+WT[lid(Y(l))]),(short)(s.len+1),(int)i};
          if(covered(q))continue;                              // kept is read-only in this phase
          int ok=accepts(q);out[t].push_back({q,ok});}}});
    for(auto&x:th)x.join();followed+=end-head;head=end;
    for(auto&v:out)for(auto&c:v){St&q=c.first;if(covered(q))continue;
      Z.push_back(q);
      if(c.second){if(q.len>=4&&!ban.count(path(Z.size()-1)))kept[keyof(q)].push_back(Z.size()-1);continue;}
      // not accepted by the walk: label each of its words directly; such a state never covers another
      stored_uncovering++;auto w=wordof(Z.size()-1);long d0=ndirect;string v=w.second;reverse(v.begin(),v.end());
      for(int cc:cent){string full=w.first+(cc<0?"":string(1,al[cc]))+v;if(nodes(full)<N0)continue;
        if(nodes(full)<=110&&closes(nk,full)){ndirect++;continue;}ref.push_back(full);}if(q.len>=5){for(int an=q.par;an>0&&Z[an].len>=4;an=Z[an].par){auto it=kept.find(keyof(Z[an]));if(it!=kept.end())for(int u:it->second)if(u==an){nbad++;ban.insert(path(an));}}}}
    if(time(0)-tl>=20){tl=time(0);fprintf(stderr,"%lds followed %zu stored %zu refused %zu solves %ld direct %ld\n",(long)(tl-t0),head,Z.size(),ref.size(),(long)nsolve,(long)ndirect);}}
  fprintf(stderr,"round %d: followed %zu, coverers found bad %ld, banned %zu, refused %zu\n",round,head,nbad,ban.size(),ref.size());
  if(nbad&&round<200&&head>=Z.size()&&time(0)-tp<1500)continue;
  printf("bad-coverers %ld rounds %d ",nbad,round+1);
  printf("alpha %s pi=%d pair (%d,%d): %s; followed %ld stored %zu refused %zu, direct %ld, %lds\n",al.c_str(),pi,P0,Q0,head>=Z.size()?"CLOSED":"stopped",followed,Z.size(),ref.size(),(long)ndirect,(long)(time(0)-t0));
  {map<size_t,int>h;for(auto&w:ref)h[w.size()]++;for(auto&e:h)printf("len %zu: %d; ",e.first,e.second);puts("");}for(size_t i=0;i<ref.size();i++)puts(ref[i].c_str());fflush(stdout);break;}}}
