// random long words, every pair (p,q) with both places at least LO from both extremes: which are reached by the two tools of fast.h.
// usage: fscan TABDIR seed words n1 n2 kind LO [minpiece]
#include "fast.h"
#include <thread>
#include <mutex>
int main(int c,char**v){loadtabs(v[1]);IND=getenv("IND")!=0;mt19937 g(atoi(v[2]));int W=atoi(v[3]),n1=atoi(v[4]),n2=atoi(v[5]),kd=atoi(v[6]),LO=atoi(v[7]);int mp=c>8?atoi(v[8]):1;vector<string> ws;while(W--)ws.push_back(randword(g,n1+g()%(n2-n1+1),kd<0?g()%6:kd));
 mutex mu;atomic<size_t> nx{0};long tot=0,exc=0,m2=0,m4=0,m5=0,miss=0;vector<thread> th;for(int z=0;z<4;z++)th.emplace_back([&]{size_t i;while((i=nx++)<ws.size()){Fast F(ws[i]);F.minpiece=mp;Tree T(ws[i]);bool bd=F.F.boundish(0,F.F.L);long a=0,b=0,d=0,e=0,e5=0,m=0;string ex;for(int p=LO;p<F.A-LO;p++)for(int q=LO;q<F.B-LO;q++){if(!F.t&&p==q)continue;a++;if(bd&&excluded(T,p,q)){b++;continue;}int r=F.run(p,q);if(r==2)d++;else if(r==4)e++;else if(r==5)e5++;else{m++;if(ex.size()<80)ex+=" ("+to_string(p)+","+to_string(q)+")";}}
  lock_guard<mutex> l(mu);tot+=a;exc+=b;m2+=d;m4+=e;m5+=e5;miss+=m;if(m)printf("%s A=%d B=%d t=%d missed %ld:%s\n",ws[i].c_str(),F.A,F.B,F.t,m,ex.c_str());}});for(auto&t:th)t.join();
 printf("kind %d, %zu words of %d..%d nodes: pairs %ld excluded %ld cut %ld four %ld longer x %ld missed %ld\n",kd,ws.size(),n1,n2,tot,exc,m2,m4,m5,miss);}
