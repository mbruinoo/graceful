// The measuring stick: which note about a half-built tree decides whether it can be finished? g++ -O2 -o stick stick.cpp
// A position = used numbers, used lengths, and for every open branch (waiting number, shape of the branch). The tree already built does not matter beyond that,
// so this is the whole position. A move gives the top node of an open branch a free number with a free length; it is finishable if some moves empty the list.
// ./stick count N          every position reachable (start: number 0 on any node of any tree of N nodes); for each note, the mixed note classes; prints the smallest pair
// ./stick data N K SEED    K positions met by random playouts on random trees of N nodes, labelled by the exact solver
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V;
// ---------- rooted tree shapes: a shape is the sorted list of its children's shapes
vector<V>kid;map<V,int>id;vector<int>sz,hgt,lvs,evn,odd_;
int shape(V c){sort(c.begin(),c.end());auto it=id.find(c);if(it!=id.end())return it->second;int s=1,h=0,l=c.empty(),e=1,o=0;for(int k:c){s+=sz[k];h=max(h,hgt[k]+1);l+=c.empty()?0:lvs[k];e+=odd_[k];o+=evn[k];}
  int i=kid.size();kid.push_back(c);id[c]=i;sz.push_back(s);hgt.push_back(h);lvs.push_back(l);evn.push_back(e);odd_.push_back(o);return i;}
void forests(int m,int maxsize,V&cur,vector<V>&out,vector<vector<int>>&bysize){ // multisets of shapes with total size m
  if(!m){out.push_back(cur);return;}for(int s=min(m,maxsize);s;s--)for(int k:bysize[s]){if(!cur.empty()&&sz[cur.back()]==s&&k>cur.back())continue;cur.push_back(k);forests(m-s,s,cur,out,bysize);cur.pop_back();}}
vector<vector<int>>shapes(int N){vector<vector<int>>b(N+1);for(int n=1;n<=N;n++){V cur;vector<V>F;forests(n-1,n-1,cur,F,b);for(auto&f:F)b[n].push_back(shape(f));}return b;}
// ---------- positions
struct Pos{int n;uint32_t un,ul;V br;}; // br: number<<20 | shape, sorted
string key(const Pos&p){string s((char*)&p.un,4);s.append((char*)&p.ul,4);s.append((const char*)p.br.data(),4*p.br.size());return s;}
Pos child(const Pos&p,int i,int y){Pos z=p;int num=p.br[i]>>20,sh=p.br[i]&0xfffff;z.br.erase(z.br.begin()+i);for(int k:kid[sh])z.br.push_back(y<<20|k);sort(z.br.begin(),z.br.end());z.un|=1u<<y;z.ul|=1u<<abs(y-num);return z;}
bool ok(const Pos&p,int i,int y){return !(p.un>>y&1)&&!(p.ul>>abs(y-(p.br[i]>>20))&1);}
unordered_map<string,char>memo;
// all=1: expand every move (every reachable position enters the memo); all=0: stop early, and branch on the open branch with fewest numbers
bool solve(const Pos&p,bool all,long&budget){if(p.br.empty())return 1;string k=key(p);auto it=memo.find(k);if(it!=memo.end())return it->second;if(--budget<0)return 0;bool win=0;
  if(all){for(size_t i=0;i<p.br.size();i++){if(i&&p.br[i]==p.br[i-1])continue;for(int y=0;y<p.n;y++)if(ok(p,i,y))win|=solve(child(p,i,y),1,budget);}}
  else{int best=-1,c=1e9;for(size_t i=0;i<p.br.size();i++){int o=0;for(int y=0;y<p.n;y++)o+=ok(p,i,y);if(o<c)c=o,best=i;}for(int y=0;y<p.n&&!win;y++)if(ok(p,best,y))win=solve(child(p,best,y),0,budget);}
  if(budget>=0)memo[k]=win;return win;}
Pos start(int n,int root){Pos p{n,1,0,{}};for(int k:kid[root])p.br.push_back(k);sort(p.br.begin(),p.br.end());return p;}
// ---------- notes
const char*NOTE[]={"lengths left","+ numbers left","+ waiting numbers","+ sizes of open branches","+ which number has which size","+ branch: size and children","+ branch: size, children, leaves","+ branch: size and even/odd depth","+ branch: size, children, leaves, height, even/odd","the whole position"};
const int NN=10;
string note(const Pos&p,int L){if(L==9)return key(p);string s;s+=char(p.n);s.append((char*)&p.ul,4);if(L>=1)s.append((char*)&p.un,4);if(L>=2){int last=-1;for(int b:p.br)if((b>>20)!=last){last=b>>20;s+=char(last);}s+='|';}
  if(L==3){string z;for(int b:p.br)z+=char(sz[b&0xfffff]);sort(z.begin(),z.end());s+=z;}
  if(L>=4){vector<string>z;for(int b:p.br){int k=b&0xfffff;string t;t+=char(b>>20);t+=char(sz[k]);if(L==5||L==6||L==8)t+=char(kid[k].size());if(L==6||L==8)t+=char(lvs[k]);if(L==8)t+=char(hgt[k]);if(L==7||L==8)t+=char(evn[k]);z.push_back(t);}sort(z.begin(),z.end());for(auto&t:z)s+=t;}
  return s;}
string pr_shape(int k){string s="(";for(int c:kid[k])s+=pr_shape(c);return s+")";}
string show(const Pos&p){string s="n="+to_string(p.n)+" used numbers";for(int i=0;i<p.n;i++)if(p.un>>i&1)s+=" "+to_string(i);s+="; used lengths";for(int i=1;i<p.n;i++)if(p.ul>>i&1)s+=" "+to_string(i);s+="; open (number:branch)";for(int b:p.br)s+=" "+to_string(b>>20)+":"+pr_shape(b&0xfffff);return s;}
Pos unkey(const string&k,int n){Pos p;p.n=n;memcpy(&p.un,&k[0],4);memcpy(&p.ul,&k[4],4);p.br.resize((k.size()-8)/4);memcpy(p.br.data(),&k[8],4*p.br.size());return p;}
int main(int c,char**v){string mode=v[1];int n=atoi(v[2]);auto by=shapes(n);
  if(mode=="count"){long B=LONG_MAX;for(int r:by[n])solve(start(n,r),1,B);
    long tot=memo.size(),fin=0;for(auto&m:memo)fin+=m.second;printf("n=%d positions %ld finishable %ld (%.3f)\n",n,tot,fin,double(fin)/tot);
    for(int L=0;L<NN;L++){unordered_map<string,pair<long,long>>C;unordered_map<string,pair<string,string>>E;for(auto&m:memo){string t=note(unkey(m.first,n),L);auto&q=C[t];(m.second?q.first:q.second)++;auto&e=E[t];string&x=m.second?e.first:e.second;if(x.empty()||m.first.size()>x.size())x=m.first;}
      long shared=0,mixed=0,right=0,classes=0;const string*bt=0;int bs=1e9;for(auto&[t,q]:C){long a=q.first,b=q.second;right+=max(a,b);if(a+b>1)shared+=a+b;if(a&&b){mixed+=a+b;classes++;auto&e=E[t];int size=0;for(auto*s:{&e.first,&e.second})for(int br:unkey(*s,n).br)size+=sz[br&0xfffff];if(size<bs||(size==bs&&bt&&t<*bt))bs=size,bt=&t;}}
      printf("L%d %-52s classes %8zu  mixed classes %7ld  positions in mixed %8ld (%.4f of those sharing a note)  best possible accuracy %.5f\n",L,NOTE[L],C.size(),classes,mixed,shared?double(mixed)/shared:0,double(right)/tot);
      if(bt){auto&e=E[*bt];printf("   finishable:     %s\n   not finishable: %s\n",show(unkey(e.first,n)).c_str(),show(unkey(e.second,n)).c_str());}fflush(stdout);}
    return 0;}
  int K=atoi(v[3]);mt19937_64 g(atoi(v[4]));int done=0,cut=0;
  while(done<K){ // uniform random recursive tree, random start node
    vector<V>a(n);for(int i=1;i<n;i++){int j=g()%i;a[i].push_back(j);a[j].push_back(i);}int root=g()%n;function<int(int,int)>f=[&](int u,int pa){V ch;for(int w:a[u])if(w!=pa)ch.push_back(f(w,u));return shape(ch);};
    Pos p=start(n,f(root,-1));int depth=1+g()%(n-2);
    for(int d=0;d<depth&&!p.br.empty();d++){vector<Pos>M,W;for(size_t i=0;i<p.br.size();i++)for(int y=0;y<n;y++)if(ok(p,i,y))M.push_back(child(p,i,y));if(M.empty())break;
      if(g()%10<9){for(auto&z:M){long b=100000;if(solve(z,0,b))W.push_back(z);if(W.size()>3)break;}shuffle(M.begin(),M.end(),g);} // mostly keep to finishable positions, else any move
      p=W.empty()||g()%8==0?M[g()%M.size()]:W[g()%W.size()];}
    if(p.br.empty())continue;long b=2000000;bool w=solve(p,0,b);if(b<0){cut++;continue;}done++;fflush(stdout);if(memo.size()>3000000)memo.clear();
    // label n unusedlengths unusednumbers #branches then per branch: number size children leaves height evendepth
    printf("%d %d %u %u %zu",w,n,(~p.ul)&((1u<<n)-2),(~p.un)&((1u<<n)-1),p.br.size());for(int br:p.br){int k=br&0xfffff;printf(" %d %d %zu %d %d %d",br>>20,sz[k],kid[k].size(),lvs[k],hgt[k],evn[k]);}puts("");}
  fprintf(stderr,"given up %d\n",cut);}
