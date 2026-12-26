// onecore TABDIR K < lines "word p q": smallest core that settles each line
#include "core.h"
#include <thread>
int main(int c,char**v){loadtabs(v[1]);IND=getenv("IND")!=0;int K=atoi(v[2]);vector<tuple<string,int,int>> J;string w;int p,q;while(cin>>w>>p>>q)J.push_back({w,p,q});mutex mu;atomic<size_t> nx{0};vector<thread> th;for(int z=0;z<4;z++)th.emplace_back([&]{size_t i;while((i=nx++)<J.size()){auto&[w,p,q]=J[i];Fast F(w);Core C(F);int f=0;bool r=C.run(p,q,K,&f);lock_guard<mutex> l(mu);printf("%s (%d,%d) %s%d %s\n",w.c_str(),p,q,r?"form ":"none ",f,C.desc.c_str());fflush(stdout);}});for(auto&t:th)t.join();}
