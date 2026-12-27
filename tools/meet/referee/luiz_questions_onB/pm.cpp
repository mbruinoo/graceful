// Referee on reader B, Luiz's questions. Part 1: every lobster with largest degree 3 and a perfect matching.
// Generator: a tree with a perfect matching and more than 2 nodes has, at the end of a longest path, a leaf whose
// neighbour has degree 2; taking the two away leaves a smaller such tree. So all are grown from one edge by hanging a
// path of 2 nodes on a node. Part 2: every lobster with largest degree 3 (grown leaf by leaf), for the bounds 10 and 13.
//   g++ -O2 -std=c++17 -o pm pm.cpp && ./pm 22 14   (about 9 min)
#include <bits/stdc++.h>
using namespace std;
typedef vector<vector<int>> G;
string enc(const G&g,int v,int p){vector<string>c;for(int w:g[v])if(w!=p)c.push_back(enc(g,w,v));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
string canon(const G&g){int n=g.size();vector<int>d(n),q;vector<char>dead(n);for(int i=0;i<n;i++)d[i]=g[i].size();int left=n;
  vector<int>lv;for(int i=0;i<n;i++)if(d[i]<=1)lv.push_back(i);
  while(left>2){vector<int>nx;for(int v:lv){dead[v]=1;left--;for(int w:g[v])if(!dead[w]&&--d[w]==1)nx.push_back(w);}lv=nx;}
  string b;for(int i=0;i<n;i++)if(!dead[i]){string s=enc(g,i,-1);if(b.empty()||s<b)b=s;}return b;}
vector<char> strip(const G&g,vector<char> in){int n=g.size();auto o=in;for(int i=0;i<n;i++)if(in[i]){int d=0;for(int w:g[i])d+=in[w];if(d<=1)o[i]=0;}return o;}
bool lobster(const G&g){vector<char>a(g.size(),1);a=strip(g,strip(g,a));for(size_t i=0;i<g.size();i++)if(a[i]){int d=0;for(int w:g[i])d+=a[w];if(d>2)return false;}return true;}
G hang(const G&g,int v,int len){G h=g;for(int k=0;k<len;k++){int m=h.size();h.push_back({v});h[v].push_back(m);v=m;}return h;}
int maxdeg(const G&g){size_t m=0;for(auto&x:g)m=max(m,x.size());return m;}
// matching by leaf-stripping; returns partner, or empty
vector<int> matching(const G&g){int n=g.size();vector<int>m(n,-1),d(n);vector<int>q;for(int i=0;i<n;i++){d[i]=g[i].size();if(d[i]==1)q.push_back(i);}
  for(size_t i=0;i<q.size();i++){int v=q[i];if(m[v]>=0)continue;int u=-1;for(int w:g[v])if(m[w]<0)u=w;if(u<0)return{};m[v]=u;m[u]=v;for(int w:g[u])if(m[w]<0&&--d[w]==1)q.push_back(w);}
  for(int x:m)if(x<0)return{};return m;}
bool balanced(const G&g,const vector<int>&m){int n=g.size();vector<int>c(n,-1);vector<int>q{0};c[0]=c[m[0]]=0;q.push_back(m[0]);
  for(size_t i=0;i<q.size();i++)for(int w:g[q[i]])if(c[w]<0){c[w]=c[m[w]]=1-c[q[i]];q.push_back(w);q.push_back(m[w]);}
  int a=count(c.begin(),c.end(),0)/2,b=n/2-a;return abs(a-b)<=1;}
// every spine: bitset of classes. y = a Y-leg, f = number of forbidden endings
struct Sp{bool y;int f;};
vector<Sp> spines(const G&g){int n=g.size();vector<vector<int>>best;size_t L=0;vector<int>path;
  function<void(int,int)>go=[&](int v,int p){path.push_back(v);if(g[v].size()==1&&p>=0&&path.size()>=L){if(path.size()>L){L=path.size();best.clear();}if(path[0]<v)best.push_back(path);}for(int w:g[v])if(w!=p)go(w,v);path.pop_back();};
  for(int i=0;i<n;i++)if(g[i].size()==1)go(i,-1);
  vector<Sp>r;for(auto&P:best){set<int>on(P.begin(),P.end());vector<int>leg;bool y=false; // leg = number of edges in the leg
    for(int v:P){int c=0;function<void(int,int)>ct=[&](int a,int p){for(int w:g[a])if(w!=p&&!on.count(w)){c++;ct(w,a);}};ct(v,-1);leg.push_back(c);if(c==3)y=true;assert(c<=3);}
    auto e=[&](const vector<int>&l){int t=l.size();return (t>=5&&l[2]==2&&l[1]<=1)||(t>=6&&l[3]==2&&l[1]==1&&l[2]==1);};
    int f=e(leg);reverse(leg.begin(),leg.end());f+=e(leg);r.push_back({y,f});}return r;}
// alpha: low side takes 0..a-1, high side a..n-1. Assign nodes in breadth-first order from a random node.
mt19937 rng(7);
struct S{int n,a;vector<int>ord,par,side,lab;vector<char>ul,ue;long long st,lim;bool rnd;
 bool go(int i){if(i==n)return true;if(lim&&++st>lim)return false;int v=ord[i],lo=side[v]?a:0,hi=side[v]?n:a;vector<int>c;for(int x=lo;x<hi;x++)if(!ul[x]&&(i==0||!ue[abs(x-lab[par[v]])]))c.push_back(x);
  if(rnd)shuffle(c.begin(),c.end(),rng);for(int x:c){lab[v]=x;ul[x]=1;int e=i?abs(x-lab[par[v]]):0;if(i)ue[e]=1;if(go(i+1))return true;ul[x]=0;if(i)ue[e]=0;}return false;}};
bool test(const G&g,const vector<int>&l){int n=g.size();set<int>a(l.begin(),l.end()),d;if((int)a.size()!=n||*a.begin()!=0||*a.rbegin()!=n-1)return false;int lo=-1,hi=n;
  for(int i=0;i<n;i++)for(int w:g[i])if(l[i]<l[w]){d.insert(l[w]-l[i]);lo=max(lo,l[i]);hi=min(hi,l[w]);}return (int)d.size()==n-1&&*d.rbegin()==n-1&&lo<hi;}
bool alpha(const G&g,vector<int>&out,bool exact){int n=g.size();for(int t=0;;t++){bool ex=exact&&t>200;
   for(int top=0;top<(ex?2:1);top++){int r=ex?0:rng()%n;S s;s.n=n;s.par.assign(n,-1);s.side.assign(n,-1);s.ord={r};s.side[r]=0;
   for(int i=0;i<(int)s.ord.size();i++){int v=s.ord[i];auto nb=g[v];if(!ex)shuffle(nb.begin(),nb.end(),rng);for(int w:nb)if(s.side[w]<0){s.side[w]=1-s.side[v];s.par[w]=v;s.ord.push_back(w);}}
   if(ex?top:rng()%2)for(int&x:s.side)x=1-x;s.a=count(s.side.begin(),s.side.end(),0);s.lab.assign(n,0);s.ul.assign(n,0);s.ue.assign(n,0);s.st=0;s.lim=ex?0:20000;s.rnd=!ex;
   if(s.go(0)){if(!test(g,s.lab)){puts("BAD LABELLING");exit(1);}out=s.lab;return true;}}
   if(ex)return false;}}
void show(const G&g,const vector<int>&l){for(size_t i=0;i<g.size();i++)for(int w:g[i])if((int)i<w)printf(" %d-%d",l[i],l[w]);puts("");}
int main(int c,char**v){int N1=atoi(v[1]),N2=atoi(v[2]);
 puts("Part 1. n | lobsters, largest degree 3, perfect matching | alpha found and tested | Y-leg | contree balanced (Cor 4.7) | at most 1 forbidden ending for some spine (Thm 4.4) | covered by neither");
 vector<G>cur{G{{1},{0}}};long long tot=0,tb=0,tn=0;int shown=0;
 for(int n=4;n<=N1;n+=2){map<string,G>nx;for(auto&g:cur)for(int i=0;i<(int)g.size();i++)if(g[i].size()<3){G h=hang(g,i,2);if(lobster(h))nx.emplace(canon(h),h);}
  cur.clear();long long k=0,al=0,y=0,b=0,t4=0,ne=0;for(auto&p:nx){cur.push_back(p.second);const G&g=p.second;if(maxdeg(g)<3)continue;k++;auto m=matching(g);if(m.empty()){puts("NO MATCHING");return 1;}
   vector<int>l;al+=alpha(g,l,false);bool bb=balanced(g,m),yy=false,f1=false;for(auto&s:spines(g)){yy|=s.y;f1|=!s.y&&s.f<=1;}y+=yy;b+=bb;t4+=f1;if(!bb&&!f1){ne++;if(shown<4){shown++;printf("  covered by neither, n=%d:",n);show(g,l);}}}
  printf("%d | %lld | %lld | %lld | %lld | %lld | %lld\n",n,k,al,y,b,t4,ne);fflush(stdout);tot+=k;tb+=al;tn+=ne;}
 printf("total %lld, alpha %lld, covered by neither %lld\n",tot,tb,tn);
 puts("Part 2. every lobster with largest degree 3: n | all | with perfect matching | without alpha (searched to the end)");
 cur={G{{1},{0}}};for(int n=3;n<=N2;n++){map<string,G>nx;for(auto&g:cur)for(int i=0;i<(int)g.size();i++)if(g[i].size()<3){G h=hang(g,i,1);if(lobster(h))nx.emplace(canon(h),h);}
  cur.clear();int k=0,pm=0,no=0;string rep;for(auto&p:nx){cur.push_back(p.second);const G&g=p.second;if(maxdeg(g)<3)continue;k++;bool M=!matching(g).empty();pm+=M;vector<int>l;
   if(!alpha(g,l,true)){no++;set<int>two;int lv2=0;for(auto&a:g){int q=0;for(int w:a)q+=g[w].size()==1;lv2+=q>=2;}
     rep+="   none: perfect matching "+to_string(M)+", nodes with two leaves "+to_string(lv2)+", spines (Y-leg,forbidden):";for(auto&s:spines(g))two.insert(s.y*10+s.f);for(int z:two)rep+=" ("+to_string(z/10)+","+to_string(z%10)+")";rep+="\n";}}
  printf("%d | %d | %d | %d\n%s",n,k,pm,no,rep.c_str());fflush(stdout);}
}
