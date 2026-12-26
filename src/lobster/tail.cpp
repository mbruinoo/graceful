// tail.cpp: test of the tail statement. Words of up to 3 steps, body 2 0 2 0 .., up to 3 steps (letters 0,1,2, no 000) with n nodes; every pair (p,q)
// outside the corner (r = 4) that the parity rule allows is searched. Pairs are asked once up to reversal and turning inside out.
// usage: tail N1 N2 budget [maxpairs per size, 0 = all] [seed]     prints every pair not found
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; typedef unsigned long long U;
#include "solve.h"
static int BASE=getenv("BASE")?atoi(getenv("BASE")):0; // only pairs with one end within 3 of an extreme; from BASE nodes on only the window up to place 11
static int NEAR=getenv("NEAR")?atoi(getenv("NEAR")):0;
static int nodes(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
int main(int c,char**v){int N1=atoi(v[1]),N2=atoi(v[2]);U bud=atoll(v[3]);long mx=c>4?atol(v[4]):0;int seed=c>5?atoi(v[5]):1;
 vector<string> en{""};for(size_t i=0;i<en.size();i++)if(en[i].size()<3)for(char l='0';l<'3';l++)en.push_back(en[i]+l);
 for(int n=N1;n<=N2;n++){set<string> W;for(int b=0;b<2;b++)for(auto&a:en)for(auto&e:en)for(int k=4;;k++){string m;for(int i=0;i<k;i++)m+=((i+b)&1)?'2':'0';string w=a+m+e;int s=nodes(w);if(s>n)break;if(s<n||w.find("000")!=string::npos)continue;string r(w.rbegin(),w.rend());W.insert(min(w,r));}
  struct J{string w;int p,q;};vector<J> js;long ex=0;for(auto&w:W){Tree g(w);int L=w.size(),A=g.sz[0],B=g.sz[(L-1)&1];for(int p=0;p<A;p++)for(int q=0;q<B;q++){if((L&1)&&p==q)continue;if((p<4&&q<4)||(A-1-p<4&&B-1-q<4))continue;if(make_pair(p,q)>make_pair(A-1-p,B-1-q))continue;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);if(!g.allowed(d)){ex++;continue;}if(BASE){int lo=min(p,q),hi=max(p,q),l2=min(A-1-p,B-1-q),h2=max(A-1-p,B-1-q);if(!((lo<=2&&(n<BASE||hi<=11))||(l2<=2&&(n<BASE||h2<=11))))continue;}if(NEAR&&!(p<NEAR&&q<NEAR)&&!(A-1-p<NEAR&&B-1-q<NEAR))continue;js.push_back({w,p,q});}}
  long all=js.size();mt19937 r(seed);if(mx&&all>mx){shuffle(js.begin(),js.end(),r);js.resize(mx);}
  atomic<int> nx(0);atomic<long> f(0),im(0),op(0);mutex m;vector<thread> h;for(int k=0;k<4;k++)h.emplace_back([&]{mt19937 g(seed*977+1);for(;;){int i=nx++;if(i>=(int)js.size())return;auto&j=js[i];Tree t(j.w);Demand d;d.add(t.sp[0],j.p);d.add(t.sp.back(),j.q);int z=solve(t,d,g,bud);if(z==1)f++;else{(z?op:im)++;lock_guard<mutex> l(m);printf("%s %d %s %d %d of %d %d\n",z?"open":"IMPOSSIBLE",n,j.w.c_str(),j.p,j.q,t.sz[0],t.sz[(j.w.size()-1)&1]);}}});for(auto&x:h)x.join();
  printf("n=%d words %zu allowed pairs %ld (excluded %ld) asked %zu found %ld impossible %ld open %ld\n",n,W.size(),all,ex,js.size(),(long)f,(long)im,(long)op);fflush(stdout);}}
