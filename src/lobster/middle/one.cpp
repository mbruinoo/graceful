// one TABDIR < lines "word p q": first layout of up to 4 (or argv[2]) pieces in any order, for each line
#include "fast.h"
#include <thread>
#include <mutex>
int main(int c,char**v){loadtabs(v[1]);IND=getenv("IND")!=0;int rm=c>2?atoi(v[2]):4;vector<tuple<string,int,int>> J;string w;int p,q;while(cin>>w>>p>>q)J.push_back({w,p,q});mutex mu;atomic<size_t> nx{0};vector<thread> th;for(int z=0;z<4;z++)th.emplace_back([&]{size_t i;while((i=nx++)<J.size()){auto&[w,p,q]=J[i];Word W(w);Reach R(W,p,q);string s="none";for(int r=2;r<=rm;r++)if(R.run(r)){s=show(W,R.g);break;}lock_guard<mutex> l(mu);printf("%s (%d,%d) %s\n",w.c_str(),p,q,s.c_str());fflush(stdout);}});for(auto&t:th)t.join();}
