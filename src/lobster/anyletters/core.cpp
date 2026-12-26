// Step for n >= 35, both ends low.  T = pairs (p,q) that the statement promises: p or q <= 4, not one of them 0 and the other <= 4 (different places if on one side).
// (A) for every pair 1 <= p,q <= 4 and all letters: some block (x on the left, y on the right, <= 16 nodes) leads to a state (dL,dR) one of whose two closing pairs (dL-1,dR), (dL,dR-1) is in T.
// (B) parity: for every M' (19..46 nodes) in which parity can exclude such a state, and all x, y with <= 16 nodes, n >= 35: M = x M' y has, for each pair not excluded, a block leaving
//     >= 19 nodes and a state with a closing pair in T that is not excluded.    usage: core blocktable states threads [larger_parity.txt]
#include "tabs.h"
#include "larger.h"
#include <thread>
#include <atomic>
#include <mutex>
Tabs T; u64 In[2]; bool inT(int p,int q){return min(p,q)<=4&&!(min(p,q)==0&&max(p,q)<=4);}
u64 openT(const string&M){Tree X(M);int sd=(M.size()-1)&1;u64 m=0;for(size_t i=0;i<T.W.size();i++)if(T.W[i][0]==sd){int a=T.W[i][1],b=T.W[i][2];auto g=[&](int p,int q){return inT(p,q)&&T.valid(X,p,q)&&!excluded(X,p,q);};if(g(a-1,b)||g(a,b-1))m|=1ull<<i;}return m;} bool low(int p,int q){return max(p,q)<=5&&inT(p,q);} // places 0..5 exist on both sides of every word with 19 or more nodes
typedef bitset<J*J> P; const int K=16;
FILE*hints=getenv("HINTS")?fopen(getenv("HINTS"),"w"):0;set<array<int,4>> said; // which block is used where: only names for witness.cpp
struct Game{ int s; vector<vector<int>> kids; P failP; u64 failW=0; 
 void rec(int U,int V,vector<int>&pu,vector<int>&pv,P pp,u64 pw){ // pending pairs, pending states; pu,pv ids of the prefixes read
  int a=U<0?0:T.wn[U],b=V<0?0:T.wn[V]; if(pp.none()&&!pw)return; bool l=a<=b; if(l&&a>=15)l=false; if(!l&&b>=15){ if(a<15)l=true; else {failP|=pp;failW|=pw;return;} }
  for(int q=0;q<3;q++){ string x=(l?U:V)<0?"":T.ws[l?U:V]; x+=char('0'+q); if(x.size()>=3&&x.substr(x.size()-3)=="000")continue; int k=T.id(x); if(k<0){ // longer than 15 nodes: no new block with it; the strand is used up
     (l?pu:pv).push_back(-1); P p2=pp;u64 w2=pw; end(l?V:U,!l,pu,pv,p2,w2); (l?pu:pv).pop_back(); continue; }
   P p2=pp;u64 w2=pw; auto&o=l?pv:pu; for(size_t j=0;j<o.size();j++)if(o[j]>=0) hit(l?k:o[j],l?o[j]:k,p2,w2); (l?pu:pv).push_back(k); if(l)rec(k,V,pu,pv,p2,w2);else rec(U,k,pu,pv,p2,w2); (l?pu:pv).pop_back(); } }
 // one strand is used up; go on reading the other (left = it is the left one)
 void end(int U,bool left,vector<int>&pu,vector<int>&pv,P pp,u64 pw){ if(pp.none()&&!pw)return; string x0=U<0?"":T.ws[U]; for(int q=0;q<3;q++){string x=x0+char('0'+q);if(x.size()>=3&&x.substr(x.size()-3)=="000")continue;int k=T.id(x);if(k<0){failP|=pp;failW|=pw;continue;}P p2=pp;u64 w2=pw;auto&o=left?pv:pu;for(int z:o)if(z>=0)hit(left?k:z,left?z:k,p2,w2);end(k,left,pu,pv,p2,w2);} }
 void hit(int x,int y,P&pp,u64&pw){ const u64*e=T.get(x,y,s); if(!e)return; int s2=(s+T.ws[x].size()+T.ws[y].size())&1; P g;for(int z=0;z<J*J;z++)if(e[z]&In[s2])g[z]=1; if(hints){P h=pp&g;for(int z=0;z<J*J;z++)if(h[z]&&said.insert({x,y,s,z}).second)fprintf(hints,"H %s %s %d %d %d\n",T.ws[x].c_str(),T.ws[y].c_str(),s,z/J,z%J);} pp&=~g; if(pw)for(size_t i=0;i<T.W.size();i++)if(pw>>i&1){int a=T.W[i][1],b=T.W[i][2];if(g[(a-1)*J+b]||g[a*J+b-1])pw&=~(1ull<<i);} } };
int main(int c,char**v){ T.states(v[2]);T.load(v[1]);int th=atoi(v[3]),CORE=4;if(c>4)loadlg(v[4]); for(size_t i=0;i<T.W.size();i++)In[T.W[i][0]]|=1ull<<i; P won[2];
for(size_t i=0;i<T.W.size();i++){int s=T.W[i][0],a=T.W[i][1],b=T.W[i][2];if(!(low(a-1,b)&&(s||a-1!=b))&&!(low(a,b-1)&&(s||a!=b-1)))In[s]&=~(1ull<<i);} printf("states with a closing pair in T: %d\n",__builtin_popcountll(In[0])+__builtin_popcountll(In[1]));
 int nf=0; for(int s=0;s<2;s++){Game g;g.s=s;vector<int> a,b;P all;for(int p=1;p<=4;p++)for(int q=1;q<=4;q++)if(s||p!=q)all[p*J+q]=1;g.rec(-1,-1,a,b,all,0);won[s]=all&~g.failP;nf+=g.failP.count();printf("(A) s%d: pairs asked %zu, failing %zu\n",s,all.count(),g.failP.count());}
 if(hints){fclose(hints);hints=0;if(getenv("ONLYA"))return 0;} // B
 auto shape=[&](const string&w){int L=w.size();if(L<8)return true;bool one=true,alt=true;for(int i=3;i<L-3;i++){if(w[i]!='1')one=false;if(w[i]=='1'||(i>3&&w[i]==w[i-1]))alt=false;}return one||alt;};
 vector<string> en={""};for(size_t i=0;i<en.size();i++)if(en[i].size()<3)for(char l='0';l<'3';l++)en.push_back(en[i]+l); map<int,set<string>> B;map<string,u64> op; for(int pat=0;pat<3;pat++)for(auto&a:en)if(a.size()==3)for(auto&e:en)if(e.size()==3)for(int k=1;k<60;k++){string m;for(int i=0;i<k;i++)m+=pat==0?'1':((i+pat)&1?'2':'0');string w=a+m+e;int n=nodes(w);if(n<19)continue;if(n>62)break;if(w.find("000")!=string::npos)continue;u64 o=openT(w);u64 full=0;for(size_t i=0;i<T.W.size();i++)if(T.W[i][0]==(int)((w.size()-1)&1))full|=1ull<<i;if((o&(In[0]|In[1]))!=(full&(In[0]|In[1]))){B[n].insert(w);op[w]=o;}} 
 for(auto&k:B){printf("n=%d parity can bind for %zu words:",k.first,k.second.size());if(k.first<28)for(auto&w:k.second)printf(" %s",w.c_str());puts("");}
 vector<string> Ms;for(auto&k:B)if(k.first<=46)for(auto&w:k.second)Ms.push_back(w); atomic<size_t> nx{0};atomic<long> ev{0},asked{0},bad{0},lu{0};mutex mu;map<array<int,3>,long> bp;int shown=0;vector<thread> ts;
 for(int t=0;t<th;t++)ts.emplace_back([&]{while(true){size_t z=nx++;if(z>=Ms.size())break;auto&M1=Ms[z];int m=nodes(M1);for(int x=0;x<T.N;x++)for(int y=0;y<T.N;y++){int k=T.wn[x]+T.wn[y];if(k>16||m+k<35)continue;string M=T.ws[x]+M1+string(T.ws[y].rbegin(),T.ws[y].rend());if(M.find("000")!=string::npos)continue;ev++;int L=M.size(),s=(L-1)&1,n=m+k;P met;
   string X,Y;int ka=0;for(int i=0;i<L;i++){X+=M[i];ka+=1+M[i]-'0';if(ka>15)break;int xi=T.id(X);Y="";int kb=0;for(int j=0;j<L;j++){Y+=M[L-1-j];kb+=1+M[L-1-j]-'0';if(ka+kb>16)break;if(n-ka-kb<19)break;string R=M.substr(i+1,L-i-j-2);u64 cl=In[(R.size()-1)&1];if(shape(R)){auto it=op.find(R);if(it!=op.end())cl&=it->second;}const u64*e=T.get(xi,T.id(Y),s);for(int q=0;q<J*J;q++)if(e[q]&cl)met[q]=1;}}
   unique_ptr<Tree> TT;auto need=[&](int p,int q){if(!TT)TT.reset(new Tree(M));return T.valid(*TT,p,q)&&!excluded(*TT,p,q);};
   for(int p=0;p<=CORE;p++)for(int q=0;q<=CORE;q++)if(won[s][p*J+q]&&!met[p*J+q]&&!(s==0&&p==q)){if(need(p,q)){if(bylarger(M,s,p,q,[&](const string&r,int a,int b){Tree X(r);int s2=(r.size()-1)&1;auto g=[&](int P,int Q){return P>=0&&Q>=0&&inT(P,Q)&&T.valid(X,P,Q)&&!excluded(X,P,Q);};return g(a-1,b)||g(a,b-1);})){lu++;continue;}bad++;lock_guard<mutex> l(mu);bp[{s,p,q}]++;{static set<string> seen;if(!seen.insert(M+to_string(p)+to_string(q)).second)continue;} if(shown++<40)printf("  STEP FAILS %s (%d,%d) n=%d\n",M.c_str(),p,q,n);}}
 } }});
 for(auto&t:ts)t.join();printf("B: words M tried %ld, met by a larger block %ld, fails %ld\n",(long)ev,(long)lu,(long)bad);for(auto&k:bp)printf("  %s s%d (%d,%d): %ld\n",k.first[0]>=10?"state":"pair",k.first[0]%10,k.first[1],k.first[2],k.second); }
