// tcut.cpp: which pairs of a tail word (up to 3 steps, body 2 0 2 0 .. of at least 4 steps, up to 3 steps; no 000) follow by the joining rule from two shorter
// tail words of at least 19 nodes each, both used outside the corner (r = 4) and not excluded? Prints for each size the pairs that do not follow, by their
// distance from the corner (max of p, q; or of the depths).
// usage: tcut N1 N2
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; typedef unsigned long long U;
#include "solve.h"
static int nodes(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
static int K=getenv("K")?atoi(getenv("K")):99;
struct Tab{int A,G;vector<vector<char>> m;}; // m[p][q]: usable
static map<string,Tab> C;static mutex cm;
static bool shape(const string&w){static const regex r("[012]{0,3}((20){2,}2?|(02){2,}0?)[012]{0,3}");return nodes(w)>=19&&w.find("000")==string::npos&&regex_match(w,r);}
static const Tab&tab(const string&w){{lock_guard<mutex> l(cm);auto it=C.find(w);if(it!=C.end())return it->second;}Tree g(w);int L=w.size();Tab t;t.A=g.sz[0];t.G=g.sz[(L-1)&1];t.m.assign(t.A,vector<char>(t.G,0));for(int p=0;p<t.A;p++)for(int q=0;q<t.G;q++){if((L&1)&&p==q)continue;if((p<4&&q<4)||(t.A-1-p<4&&t.G-1-q<4))continue;if(min(p,q)>K&&min(t.A-1-p,t.G-1-q)>K)continue;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);t.m[p][q]=g.allowed(d);}lock_guard<mutex> l(cm);return C.emplace(w,t).first->second;}
int main(int c,char**v){vector<string> en{""};for(size_t i=0;i<en.size();i++)if(en[i].size()<3)for(char l='0';l<'3';l++)en.push_back(en[i]+l);
 for(int n=atoi(v[1]);n<=atoi(v[2]);n++){set<string> W;for(int b=0;b<2;b++)for(auto&a:en)for(auto&e:en)for(int k=4;;k++){string m;for(int i=0;i<k;i++)m+=((i+b)&1)?'2':'0';string w=a+m+e;int s=nodes(w);if(s>n)break;if(s<n||w.find("000")!=string::npos)continue;W.insert(w);}
  vector<string> ws(W.begin(),W.end());atomic<int> nx(0);long asked=0,left=0;map<int,long> hist;string ex;int worst=-1;mutex m;vector<thread> h;for(int k=0;k<4;k++)h.emplace_back([&]{for(;;){int i=nx++;if(i>=(int)ws.size())return;const string&w=ws[i];const Tab&t=tab(w);int L=w.size();Tree g(w);vector<vector<char>> ok(t.A,vector<char>(t.G,0));
    auto run=[&](const string&w,bool rev){for(int k=1;k<L;k++){string x=w.substr(0,k),y=w.substr(k);if(!shape(x)||!shape(y))continue;string yr(y.rbegin(),y.rend());const Tab&X=tab(x),&Y=tab(yr);Tree tx(x);int zs=(k-1)&1,gs=(L-1)&1;int Gx=tx.sz[gs],Ax=X.A;int P=X.G;
      // variant 1: x low on the side of the last step; p inside x
      // (w,p,q) if (x,p,P-1-d) and (yr,q-Gx,d).  If zs==gs the side of z is the side of the last step.
      (void)zs;for(int p=0;p<Ax;p++)for(int c=0;c<Y.A;c++){int q=Gx+c;int p1=rev?q:p,q1=rev?p:q;if(p1>=t.A||q1>=t.G||ok[p1][q1])continue;for(int d=0;d<P&&d<Y.G;d++)if(X.m[p][P-1-d]&&Y.m[c][d]){ok[p1][q1]=1;break;}}}};run(w,false);run(string(w.rbegin(),w.rend()),true);
    long a=0,b=0;map<int,long> hh;string e2;int w2=-1;for(int p=0;p<t.A;p++)for(int q=0;q<t.G;q++)if(t.m[p][q]){a++;if(!(ok[p][q]||ok[t.A-1-p][t.G-1-q])){int r=min(max(p,q),max(t.A-1-p,t.G-1-q));b++;hh[r]++;if(r>w2){w2=r;e2=w+" "+to_string(p)+" "+to_string(q)+" of "+to_string(t.A)+" "+to_string(t.G);}}}
    lock_guard<mutex> l(m);asked+=a;left+=b;for(auto&z:hh)hist[z.first]+=z.second;if(w2>worst){worst=w2;ex=e2;}}});for(auto&x:h)x.join();
  printf("n=%d words %zu pairs %ld left %ld worst %d: %s |",n,ws.size(),asked,left,worst,ex.c_str());for(auto&z:hist)if(z.first>=worst-3)printf(" %d:%ld",z.first,z.second);puts("");fflush(stdout);C.clear();}}
