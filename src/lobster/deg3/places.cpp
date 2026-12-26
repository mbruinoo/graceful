// Puts places on the certificate written by drive (REC=file): lines "B x y s p q a b [places]" and "C x p d" become the input of second.cpp. Search only; second.cpp tests every line.
// usage: places threads < raw certificate > certificate     lines without a labelling found go to stderr
#include "common.h"
#include "small_solver.h"
#include <thread>
#include <atomic>
#include <mutex>
struct Cut{const Tree&T;int n,left=0;vector<int> pl;vector<char> o[2],us;long cnt=0,lim=0;mt19937&g;Cut(const Tree&t,mt19937&g_):T(t),n(t.n),g(g_){}
 bool put(int v,int x,int t,vector<int>&m){int s=T.side[v];if(x<0||x>=T.S[s]||o[s][x])return false;for(int u:T.nb[v])if(pl[u]>=0){int z=x+pl[u];if(z<t||z>n-2||us[z]){for(int k:m)us[k]=0;m.clear();return false;}us[z]=1;m.push_back(z);}pl[v]=x;o[s][x]=1;left--;return true;}
 void un(int v,vector<int>&m){for(int z:m)us[z]=0;o[T.side[v]][pl[v]]=0;pl[v]=-1;left++;}
 bool rec(int t){while(t<n-1&&us[t])t++;if(t==n-1)return !left;if(++cnt>lim)return false;vector<array<int,4>> c;for(auto&e:T.ed)for(int r=0;r<2;r++){int u=e[r],v=e[1-r];if(pl[u]>=0&&pl[v]<0)c.push_back({v,t-pl[u],-1,0});if(!r&&pl[u]<0&&pl[v]<0)for(int i=0;i<=t;i++)c.push_back({u,i,v,t-i});}shuffle(c.begin(),c.end(),g);
  for(auto&k:c){vector<int> a,b;if(!put(k[0],k[1],t,a))continue;if(k[2]<0){if(rec(t+1))return true;}else if(put(k[2],k[3],t,b)){if(rec(t+1))return true;un(k[2],b);}un(k[0],a);if(cnt>lim)return false;}return false;}
 bool run(int p,int q,long L){pl.assign(n,-1);for(int s=0;s<2;s++)o[s].assign(T.S[s],0);us.assign(n,0);left=n;cnt=0;lim=L;vector<int> m;if(!put(T.sp[0],p,0,m))return false;if(T.sp.size()>1){if(!put(T.sp.back(),q,0,m))return false;}else if(p!=q)return false;return rec(0);}};
int main(int c,char**v){int th=atoi(v[1]);vector<string> J;string l;while(getline(cin,l))J.push_back(l);atomic<size_t> nx{0};atomic<long> bad{0};mutex mu;vector<thread> ts;for(int t=0;t<th;t++)ts.emplace_back([&,t]{mt19937 g(t+1);size_t i;string out;while((i=nx++)<J.size()){istringstream f(J[i]);string k,x,y;int s,p,q,a,b,z;vector<int> pl;f>>k>>x;string h;if(k=="B"){f>>y>>s>>p>>q>>a>>b;while(f>>z)pl.push_back(z);if(pl.empty()){Two F(x,y,s,g);for(long L=200;L<20000000&&pl.empty();L*=2)if(F.run(p,q,a,b,L,6))pl=F.pl;}h="B "+x+" "+y+" "+to_string(s)+" "+to_string(p)+" "+to_string(q)+" "+to_string(a)+" "+to_string(b)+" :";}
   else{f>>p>>z;Tree T(x);int e=T.S[(x.size()-1)&1]-1-z;Cut C(T,g);for(long L=200;L<20000000&&pl.empty();L*=2)for(int r=0;r<6&&pl.empty();r++)if(C.run(p,e,L))pl=C.pl;h="C "+x+" "+to_string(p)+" "+to_string(e)+" :";}
   if(pl.empty()){bad++;lock_guard<mutex> l(mu);fprintf(stderr,"no places: %s\n",J[i].c_str());continue;}for(int z2:pl)h+=" "+to_string(z2);out+=h+"\n";if(out.size()>60000){lock_guard<mutex> l(mu);fputs(out.c_str(),stdout);out.clear();}}lock_guard<mutex> l(mu);fputs(out.c_str(),stdout);});for(auto&t:ts)t.join();fprintf(stderr,"%zu pieces, %ld without places\n",J.size(),(long)bad);}
