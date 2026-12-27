// my own complete tables of possible (p,q) for every word of class D with at most N nodes: a complete search per pair
#include "rb.h"
int main(int c,char**v){string dir=v[1];int N=atoi(v[2]);vector<W>ws_;function<void(W&,int)>g=[&](W&w,int n){if(w.size()>=2)ws_.push_back(w);for(int x=0;x<4;x++)if(n+NN[x]<=N){w.push_back(x);if(no000(w))g(w,n+NN[x]);w.pop_back();}};W w;g(w,0);
 mutex mu;atomic<size_t>nx{0};vector<u64>out;atomic<u64>q{0},ex{0},exmet{0},capd{0},exc6{0};vector<thread>th;
 for(int i=0;i<4;i++)th.emplace_back([&]{vector<u64>o;for(;;){size_t j=nx++;if(j>=ws_.size())break;W&w=ws_[j];W r=rv(w);if(code(r)<code(w))continue;T t(w);int A=t.cnt[0],C=t.cnt[t.side[t.sp.back()]];bool sm=!t.side[t.sp.back()];
    for(int P=0;P<A;P++)for(int Q=0;Q<C;Q++){if(sm&&P==Q)continue;if(P+Q>A-1-P+C-1-Q)continue;Solver s(t,j*7919+P*64+Q);int g=s.solve(P,Q,2000000000ull,1);q++;if(g<0)capd++;bool e=excl(t,P,Q);if(e)ex++;if(e&&g==1)exmet++;
      if(g==1){if(!isalpha(t,s.pl))abort();o.push_back(key(code(w),P,Q));o.push_back(key(code(r),Q,P));o.push_back(key(code(w),A-1-P,C-1-Q));o.push_back(key(code(r),C-1-Q,A-1-P));}}}
    lock_guard<mutex>l(mu);out.insert(out.end(),o.begin(),o.end());});
 for(auto&t:th)t.join();sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());ofstream f(dir+"/tiny.bin",ios::binary);f.write((char*)out.data(),out.size()*8);
 printf("N %d words %zu asked %llu capped %llu excluded %llu excluded-but-met %llu possible %zu\n",N,ws_.size(),(u64)q,(u64)capd,(u64)ex,(u64)exmet,out.size());}
