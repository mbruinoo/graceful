// From a given line of a path or spider (v on slot 0) down to the single edge: 3-steps until some leg tip comes off alone, take it off, repeat.
// Read upward this is a tower of leaf inserts and J-steps from the edge to the line.
// usage: down J seed "a1 a2 .. | b1 b2 .. [| ..]" (slots along each leg)    prints the tower, edge first
#include <bits/stdc++.h>
using namespace std; typedef unsigned char u8; typedef vector<int> V;
struct L{int N;array<u8,200>i;};
string key(const L&x){return string((const char*)x.i.data(),x.N);}
V tgt;int J;size_t W;
bool legs(const L&x,V&o,vector<V>*wk=0){static thread_local int a[202][2];static thread_local u8 dg[202];int n=x.N+1;memset(dg,0,n);V ch;
  for(int l=1;l<=x.N;l++){int p=x.i[l-1],q=p+l;if(p==0){ch.push_back(q);if(dg[q]==2)return false;a[q][dg[q]++]=0;}else{if(dg[p]==2||dg[q]==2)return false;a[p][dg[p]++]=q;a[q][dg[q]++]=p;}}
  o.clear();int tot=0;for(int c:ch){int pr=0,u=c,k=1;V w0{0,c};while(dg[u]==2){int w=a[u][0]==pr?a[u][1]:a[u][0];if(w==0)return false;pr=u;u=w;k++;if(wk)w0.push_back(w);if(k>n)return false;}o.push_back(k);tot+=k;if(wk)wk->push_back(w0);}
  if(tot!=x.N)return false;sort(o.rbegin(),o.rend());return true;}
int breaks(const L&x){V o;vector<V>w;legs(x,o,&w);int b=0;for(auto&p:w)for(size_t i=0;i+2<p.size();i++){int d=p[i+2]-p[i];if(abs(d)!=1)b++;else if(i&&abs(p[i+1]-p[i-1])==1&&p[i+1]-p[i-1]!=-d)b++;}return b;}
bool fits(const V&a){if(a.size()>tgt.size())return false;for(size_t i=0;i<a.size();i++)if(a[i]>tgt[i])return false;return true;}
template<class F>void moves(const L&x,const V&lg,F f){int N=x.N,n=N+1;vector<int>cap(n,2);cap[0]=lg.size();for(int l=1;l<=N;l++)cap[x.i[l-1]]--,cap[x.i[l-1]+l]--;V fr;for(int s=0;s<n;s++)if(cap[s]>0)fr.push_back(s);
  int R[5];V o;L y=x;
  function<void(int,int)>place=[&](int t,int j){if(t==j){if(legs(y,o)&&o==lg)f(y);return;}int l=R[t];
    for(size_t k=0;k<fr.size();k++){int s=fr[k];if(cap[s]<=0||s+l>N||cap[s+l]<=0||s==x.i[l-1])continue;bool dup=false;for(size_t q=0;q<k;q++)dup|=fr[q]==s;if(dup)continue;cap[s]--;cap[s+l]--;y.i[l-1]=s;place(t+1,j);cap[s]++;cap[s+l]++;}y.i[l-1]=x.i[l-1];};
  function<void(int,int,int)>pick=[&](int t,int from,int j){if(t==j){place(0,j);return;}for(int l=from;l<=N;l++){R[t]=l;int p=x.i[l-1];cap[p]++;cap[p+l]++;fr.push_back(p);fr.push_back(p+l);pick(t+1,l+1,j);fr.pop_back();fr.pop_back();cap[p]--;cap[p+l]--;}};
  for(int j=1;j<=J;j++)pick(0,1,j);}
template<class F>void ins(const L&x,F f){int N=x.N;for(int s=1;s<=N+1;s++){int K=0,mn=999;for(int l=1;l<=N;l++){int i=x.i[l-1];if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;for(int q:{s-d,s+d}){if(q<0||q>N+1)continue;L y;y.N=N+1;for(int l=1;l<=N;l++){int i=x.i[l-1],j=i+l;int a=i+(i>=s),b=j+(j>=s);y.i[b-a-1]=a;}y.i[d-1]=min(s,q);V o;if(legs(y,o)&&fits(o))f(y,o);}}}

int main(int c,char**v){J=atoi(v[1]);vector<V>w(1);{stringstream s(v[3]);string z;while(s>>z)if(z=="|")w.push_back({});else w.back().push_back(stoi(z));}
 L x0;x0.N=0;for(auto&p:w)x0.N+=p.size();for(auto&p:w){int q=0;for(int r:p){x0.i[abs(r-q)-1]=min(r,q);q=r;}}
 for(int sd=atoi(v[2]);sd<atoi(v[2])+200;sd++){mt19937 rg(sd);vector<pair<char,L>>T;L x=x0;bool dead=false;
  while(x.N>1&&!dead){V lg;legs(x,lg);vector<L>Q{x};V par{-1};unordered_set<string>S{key(x)};int hit=-1;L nx;
    for(size_t h=0;h<Q.size()&&hit<0;h++){L y=Q[h];vector<V>wk;V o;legs(y,o,&wk);shuffle(wk.begin(),wk.end(),rg);
      for(auto&p:wk){int g=p.back(),d=abs(g-p[p.size()-2]);bool ok=true;for(int l=1;l<=y.N&&ok;l++)if(l!=d){int i=y.i[l-1];ok=(l>d)==(i<g&&g<i+l);}if(!ok)continue;L z;z.N=y.N-1;for(int l=1;l<=y.N;l++)if(l!=d){int i=y.i[l-1],j=i+l;i-=i>g;j-=j>g;z.i[j-i-1]=i;}hit=h;nx=z;break;}
      if(hit>=0)break;if(Q.size()<3000){vector<L>nb;moves(y,lg,[&](const L&z){nb.push_back(z);});shuffle(nb.begin(),nb.end(),rg);for(auto&z:nb)if(S.insert(key(z)).second){Q.push_back(z);par.push_back(h);}}}
    if(hit<0){dead=true;break;}V ch;for(int a=hit;a>=0;a=par[a])ch.push_back(a);for(size_t k=0;k<ch.size();k++);reverse(ch.begin(),ch.end());for(size_t k=0;k<ch.size();k++)T.push_back({k+1<ch.size()?'3':'i',Q[ch[k]]});x=nx;}
  if(dead)continue;T.push_back({'s',x});reverse(T.begin(),T.end());int n3=0;for(auto&p:T)n3+=p.first=='3';
  // op of a line = how it was got from the line before it
  printf("TOWER %zu lines, %d %d-steps, seed %d\n",T.size(),n3,J,sd);for(auto&p:T){vector<V>k;V o;legs(p.second,o,&k);printf("%c",p.first);for(auto&q:k){printf(" |");for(size_t i=1;i<q.size();i++)printf(" %d",q[i]);}puts("");}return 0;}
 puts("STUCK");}
