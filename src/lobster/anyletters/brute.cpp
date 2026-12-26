// Sizes 26..34: every word of class K with n nodes, every pair of end places (p,q) < 12: is it reached by one block (<=16 nodes) into a kept state that the rest (6..25 nodes, exact table) closes?
// usage: brute blocktable TABDIR states n threads
#include "tabs.h"
#include <thread>
#include <atomic>
#include <mutex>
int main(int c,char**v){ Tabs T;T.states(v[3]);T.load(v[1]);T.exact(v[2],6,25);int n=atoi(v[4]),th=atoi(v[5]); vector<string> pre;{vector<string> q={""};while(q.size()){string w=q.back();q.pop_back();if(nodes(w)>=9){pre.push_back(w);continue;}for(int l=0;l<3;l++){string u=w+char('0'+l);if(u.find("000")==string::npos)q.push_back(u);}}}
 atomic<size_t> nx{0};atomic<long> words{0};mutex mu;map<array<int,3>,long> bad;map<array<int,3>,string> ex; vector<thread> ts;
 for(int t=0;t<th;t++)ts.emplace_back([&]{ map<array<int,3>,long> lb;map<array<int,3>,string> le;long lw=0;
  auto eval=[&](const string&M){ lw++;int L=M.size(),s=(L-1)&1;bitset<J*J> met;int pi[16],pn[16],si[16],sn[16];int a=0,b=0;{u64 z=1;int k=0;for(int i=0;i<L;i++){z=z<<2|(M[i]-'0');k+=1+M[i]-'0';if(k>15)break;auto it=T.wid.find(z);pi[a]=it->second;pn[a++]=k;}z=1;k=0;for(int i=L-1;i>=0;i--){z=z<<2|(M[i]-'0');k+=1+M[i]-'0';if(k>15)break;auto it=T.wid.find(z);si[b]=it->second;sn[b++]=k;}}
   u64 full=1;for(char ch:M)full=full<<2|(ch-'0');
   for(int i=0;i<a;i++)for(int j=0;j<b;j++){int k=pn[i]+sn[j];if(k>16)break;int m=n-k;if(m>25||m<6)continue;int len=L-i-j-2;u64 mc=(full>>(2*(j+1)))&((1ull<<(2*len))-1);mc|=1ull<<(2*len);auto it=T.cm.find(mc);u64 cl=it->second;const u64*e=T.get(pi[i],si[j],s);if(!e)continue;for(int z=0;z<J*J;z++)if(e[z]&cl)met[z]=1;}
   unique_ptr<Tree> X;for(int p=0;p<J;p++)for(int q=0;q<J;q++)if(!met[p*J+q]){array<int,3> key={s,p,q};auto&cn=lb[key];if(cn>300){cn++;continue;}if(!X)X.reset(new Tree(M));if(!T.valid(*X,p,q)||excluded(*X,p,q))continue;if(!cn++)le[key]=M;} };
  function<void(string&,int)> go=[&](string&w,int k){if(k==n){eval(w);return;}for(int l=0;l<3&&k+1+l<=n;l++){int z=w.size();if(!l&&z>=2&&w[z-1]=='0'&&w[z-2]=='0')continue;w+=char('0'+l);go(w,k+1+l);w.pop_back();}};
  while(true){size_t i=nx++;if(i>=pre.size())break;string w=pre[i];go(w,nodes(w));} lock_guard<mutex> l(mu);words+=lw;for(auto&k:lb)bad[k.first]+=k.second;for(auto&k:le)ex[k.first]=k.second;});
 for(auto&t:ts)t.join();printf("n=%d words %ld; not met by a block, per pair (counts over 300 per thread include excluded pairs):\n",n,(long)words);for(int s=0;s<2;s++)for(int p=0;p<J;p++){printf(" s%d p%-2d",s,p);for(int q=0;q<J;q++)printf(" %8ld",bad.count({s,p,q})?bad[{s,p,q}]:0);puts("");}
 int z=0;for(auto&k:bad)if(k.second&&k.second<50&&z++<20)printf("  few: s%d (%d,%d) %ld e.g. %s\n",k.first[0],k.first[1],k.first[2],k.second,ex[k.first].c_str()); }
