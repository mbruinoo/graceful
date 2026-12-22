// Towers for spiders with v (slot 0) the centre: leaf inserts and re-numberings of at most J brackets, with parents kept.
// Cost of a line = number of J-steps used. Per leg vector keep the W best lines by (cost, breaks, random).
// usage: tower J W seed leg leg ...    env: BW = weight of breaks against cost (default 0), MAXC = steps allowed between two inserts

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
struct E{L x;int cost,br,par;char op;unsigned r;};
L fromwalk(const V&A,const V&B){L x;x.N=A.size()+B.size();for(auto*P:{&A,&B}){int p=0;for(int q:*P){x.i[abs(p-q)-1]=min(p,q);p=q;}}return x;}
int main(int c,char**v){J=atoi(v[1]);W=atol(v[2]);mt19937 rg(atoi(v[3]));for(int i=4;i<c;i++)tgt.push_back(atoi(v[i]));sort(tgt.rbegin(),tgt.rend());int tot=accumulate(tgt.begin(),tgt.end(),0);
 double BW=getenv("BW")?atof(getenv("BW")):0;int MAXC=getenv("MAXC")?atoi(getenv("MAXC")):6;bool capd=false;int BMAX=getenv("BMAX")?atoi(getenv("BMAX")):999;
 vector<E>all;map<V,vector<int>>cur;L e;e.N=1;e.i[0]=0;int st=1;int B1=getenv("B1")?atoi(getenv("B1")):999;
 if(getenv("INIT")){ifstream f(getenv("INIT"));string l;while(getline(f,l)){size_t q=l.find(':'),r=l.find('|');if(q==string::npos||r==string::npos)continue;V A,B;int z;{stringstream t(l.substr(q+1,r-q-1));while(t>>z)A.push_back(z);}{stringstream t(l.substr(r+1));while(t>>z)B.push_back(z);}L x=fromwalk(A,B);V o;legs(x,o);all.push_back({x,0,breaks(x),-1,'s',rg()});cur[o].push_back(all.size()-1);st=x.N;}}
 else{all.push_back({e,0,0,-1,'s',0});cur[{1}]={0};}
 auto sc=[&](int a){return all[a].cost+BW*all[a].br;};
 auto less_=[&](int a,int b){double x=sc(a),y=sc(b);return x!=y?x<y:all[a].br!=all[b].br?all[a].br<all[b].br:all[a].r<all[b].r;};
 for(int s=st;s<=tot;s++){
  if(J)for(auto&kv:cur){unordered_set<string>S;auto&A=kv.second;for(int a:A)S.insert(key(all[a].x));V fr=A;
    for(int rd=0;rd<MAXC&&fr.size();rd++){vector<vector<L>>out(fr.size());
      #pragma omp parallel for schedule(dynamic,1)
      for(size_t g=0;g<fr.size();g++)moves(all[fr[g]].x,kv.first,[&](const L&y){out[g].push_back(y);});
      V nf;for(size_t g=0;g<fr.size();g++)for(auto&y:out[g])if(S.insert(key(y)).second){int b=breaks(y);if(b>BMAX)continue;all.push_back({y,all[fr[g]].cost+1,b,fr[g],'3',rg()});nf.push_back(all.size()-1);}
      A.insert(A.end(),nf.begin(),nf.end());sort(A.begin(),A.end(),less_);if(A.size()>W)A.resize(W),capd=true;set<int>in(A.begin(),A.end());fr.clear();for(int a:nf)if(in.count(a))fr.push_back(a);}}
  if(s==tot){int b=-1;for(auto&kv:cur)for(int a:kv.second)if(all[a].br<=B1&&(b<0||less_(a,b)))b=a;if(b<0){puts("NOT FOUND (no line with few breaks at the end)");return 0;}printf("FOUND legs");for(int g:tgt)printf(" %d",g);printf(" : %d %d-steps, breaks at the end %d\n",all[b].cost,J,all[b].br);V ch;for(int a=b;a>=0;a=all[a].par)ch.push_back(a);reverse(ch.begin(),ch.end());
    for(int a:ch){V o;vector<V>w;legs(all[a].x,o,&w);printf("%c %d br%d :",all[a].op,all[a].x.N+1,all[a].br);sort(w.begin(),w.end(),[](const V&p,const V&q){return p.size()>q.size();});for(auto&p:w){printf(" |");for(size_t k=1;k<p.size();k++)printf(" %d",p[k]);}puts("");}return 0;}
  map<V,vector<int>>nx;map<V,unordered_map<string,int>>seen;
  for(auto&kv:cur)for(int a:kv.second){int cs=all[a].cost;L X=all[a].x;ins(X,[&](const L&y,const V&o){auto&m=seen[o];auto k=key(y);auto it=m.find(k);if(it==m.end()){int b=breaks(y);if(b>BMAX)return;all.push_back({y,cs,b,a,'i',rg()});m[k]=all.size()-1;nx[o].push_back(all.size()-1);}else if(all[it->second].cost>cs){all[it->second].cost=cs;all[it->second].par=a;}});}
  for(auto&kv:nx){auto&A=kv.second;sort(A.begin(),A.end(),less_);if(A.size()>W)A.resize(W),capd=true;}
  cur=nx;if(cur.empty())break;if(getenv("LOG"))fprintf(stderr,"%d: %zu vectors %zu lines\n",s+1,cur.size(),all.size());}
 printf("NOT FOUND%s\n",capd?" (cap)":" (exact in the class)");}
