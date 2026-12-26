#pragma once
#include "ends.hpp"
#include <thread>
#include <mutex>
static long PB=100000;
struct Tables{map<string,Node> tree;map<string,V> piece; // piece key y|q1 -> labelling (first at 2,3,4 or 5)
  set<string> start;long nh=0,ng=0,open=0;
  static bool pieceLab(const string&y,int q1,V&out,bool&complete){complete=true;int first=(1-((int)y.size()-1))&1;
    for(int h:(q1?V{2,3,4}:V{2,3,4,5})){if(first==1&&h==q1)continue;
      Dfs D;D.f.add(y,first,true);D.fix.assign(D.f.N,-1);if(h>=D.f.sz[first]||q1>=D.f.sz[1])continue;
      D.fix[0]=h;D.fix[D.f.N-(y.back()-'0'+1)]=q1;auto term=[&](V&pl,uint64_t){out=pl;return true;};
      if(y.size()==1)continue;
      if(D.luby(term,PB))return true;if(D.out)complete=false;}
    return false;}
  void make(int nt,bool talk){
    auto H=heavyStarts();nh=H.size();int mr=0;for(auto&s:H)mr=max(mr,nodes(s.T.substr(2)));
    vector<string> Y;backwords(18,99,Y);vector<St> all=H;vector<string> big;
    long nbig=0,npl=0,nmiss=0,ninc=0;
    for(auto&y:Y){int n=nodes(y);if(n>=11)big.push_back(y);}
    nbig=big.size();mutex mu;atomic<size_t> ix{0};vector<thread> th;map<string,bool> ok;
    for(int t=0;t<nt;t++)th.emplace_back([&]{for(;;){size_t i=ix++;if(i>=big.size())return;auto&y=big[i];int first=(1-((int)y.size()-1))&1;int b=cnt(y,first,1);
      for(int q=0;q<b;q++){V o;bool co;bool r=pieceLab(y,q,o,co);lock_guard<mutex> g(mu);if(r){piece[y+"|"+to_string(q)]=o;npl++;}else {nmiss++;if(!co)ninc++;}}}});
    for(auto&t:th)t.join();th.clear();if(talk){printf("pieces done: %ld labelled, %ld without\n",npl,nmiss);fflush(stdout);}
    long four=0;
    for(auto&y:Y){int n=nodes(y);if(n<2)continue;int first=(1-((int)y.size()-1))&1;int a=cnt(y,first,0),b=cnt(y,first,1);
      for(int t=1;t<b;t++){bool f=n>=11&&piece.count(y+"|"+to_string(t))&&piece.count(y+"|"+to_string(t-1));
        if(f){four++;for(char x='0';x<'3';x++){int ax=on(x,0,0),bx=on(x,0,1);int bN=C+1+t-bx-b,aN=C+1-ax-a;
            if(bN<a+ax||aN<1||aN+bN<20||C-t<ax+a+2||C<bx+b+2||C+C-t<20){printf("SIZE %s t=%d\n",y.c_str(),t);open++;}
            if(a+ax-1<4||a+1<5||b+1<5){printf("PAIR %s\n",y.c_str());open++;}}
          continue;}
        for(int si=0;si<2;si++){St U{si,a,b-t,"","","",y};all.push_back(U);ng++;}}}
    for(auto&s:all)start.insert(s.key());
    ix=0;atomic<long> op{0};
    for(int t=0;t<nt;t++)th.emplace_back([&,t]{rng.seed(99+t);map<string,Node> done;set<string> bad;for(;;){size_t i=ix++;if(i>=all.size())return;map<string,Node> o;bool r=false;
      for(int d=1;d<=5&&!r;d++){r=solve(all[i],d,d<4?100000:1000000,o,done,bad);if(d==3)bad.clear();}
      if(done.size()>20000){done.clear();bad.clear();}
      lock_guard<mutex> g(mu);if(r)tree.insert(o.begin(),o.end());else{op++;printf("OPEN %s\n",all[i].key().c_str());fflush(stdout);}}});
    for(auto&t:th)t.join();open+=op;
    long lay=0;for(auto&x:tree)lay+=x.second.kind==4;
    if(talk)printf("C=%d heavy endings %ld (rest at most %d nodes); y of 11..18 nodes: %ld words, %ld pieces labelled, %ld pairs without (%ld of them not searched to the end); (y,t) by four layers %ld; good endings by trees %ld; layouts %ld; OPEN %ld\n",C,nh,mr,nbig,npl,nmiss,ninc,four,ng,lay,open);fflush(stdout);}
  void save(const char*fn){FILE*f=fopen(fn,"w");for(auto&x:tree){fprintf(f,"%s %d",x.first.c_str(),x.second.kind);if(x.second.kind==4){auto&l=x.second.l;fprintf(f," %d %d %d %d %d %d %d %d %d :",l.nx,l.f,l.k,l.i0,l.t,l.g,l.n0,l.d1,l.d2);for(int p:l.pl)fprintf(f," %d",p);}fprintf(f,"\n");}fclose(f);}
};
