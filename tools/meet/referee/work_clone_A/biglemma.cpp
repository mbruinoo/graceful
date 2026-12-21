// biglemma SEED SECONDS MAXDOTS: random lines grown by random single and two-leaf inserts; clone lemma on random clean sets.
#include "gl.h"
mt19937 R;int rnd(int n){return R()%n;}
// insert slots at gaps g1<=g2 (new dot in gap g: between g-1 and g); solve for parents
bool ins(Line&L,int k,bool wantclean){int m=dots(L);vector<int> g(k);for(int&x:g)x=rnd(m)+1;sort(g.begin(),g.end()); // never left of slot 0
 auto up=[&](int s){int r=s;for(int x:g)r+=x<=s;return r;};vector<int> nw(k);for(int i=0;i<k;i++)nw[i]=g[i]+i;
 int M=m+k;vector<char> h(M,0);Line P;for(auto&e:L){pii f(up(e.first),up(e.second));int d=f.second-f.first;if(h[d])return false;h[d]=1;P.push_back(f);}
 vector<int> mis;for(int d=1;d<M;d++)if(!h[d])mis.push_back(d);if((int)mis.size()!=k)return false;shuffle(mis.begin(),mis.end(),R);
 set<int> N(nw.begin(),nw.end());for(int i=0;i<k;i++){vector<int> o;for(int s:{nw[i]-mis[i],nw[i]+mis[i]})if(s>=0&&s<M&&!N.count(s))o.push_back(s);if(o.empty())return false;P.push_back({nw[i],o[rnd(o.size())]});}
 norm(P);if(wantclean&&!clean(P,nw))return false;L=P;return true;}
int main(int c,char**v){R.seed(atoi(v[1]));double T=atof(v[2]);int MX=atoi(v[3]);auto t0=chrono::steady_clock::now();long nl=0,sets[9]={0},prs=0,bad=0,irr2=0,mxd=0,sum=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){Line L={{0,1}};int N=20+rnd(MX-19),fail=0;
  while(dots(L)<N&&fail<300000){int k=rnd(3)?2:1;if(rnd(12)==0)k=3;if(!ins(L,k,false))fail++;}
  int m=dots(L);if(m<12)continue;if(!graceful(L)){puts("generator bug");return 1;}nl++;mxd=max(mxd,(long)m);sum+=m;
  auto d=degs(L);vector<int> lv;for(int i=0;i<m;i++)if(d[i]==1)lv.push_back(i);int k=lv.size();
  vector<vector<int>> w(k,vector<int>(L.size()));for(int i=0;i<k;i++){int l=abs(lv[i]-parent(L,lv[i]));for(size_t e=0;e<L.size();e++)w[i][e]=over(L[e],lv[i])-(l<len(L[e]));}
  vector<vector<int>> C;map<vector<int>,vector<int>> one;for(int i=0;i<k;i++)one[w[i]].push_back(i);vector<int> z(L.size(),0);
  if(one.count(z))for(int i:one[z])C.push_back({lv[i]});
  auto neg=[&](vector<int> a){for(int&x:a)x=-x;return a;};
  for(int i=0;i<k;i++){auto it=one.find(neg(w[i]));if(it!=one.end()&&w[i]!=z)for(int j:it->second)if(j>i)C.push_back({lv[i],lv[j]}),irr2++;}
  for(int i=0;i<k;i++)if(w[i]!=z)for(int j=i+1;j<k;j++)if(w[j]!=z){auto a=w[i];for(size_t e=0;e<a.size();e++)a[e]+=w[j][e];if(a==z)continue;auto it=one.find(neg(a));if(it!=one.end())for(int h:it->second)if(h>j)C.push_back({lv[i],lv[j],lv[h]});}
  int b=C.size();for(int t=0;t<20&&b>1;t++){set<int> u;int q=2+rnd(4);for(int i=0;i<q;i++){auto&x=C[rnd(b)];bool dis=true;for(int y:x)dis&=!u.count(y);if(dis)u.insert(x.begin(),x.end());}C.push_back(vector<int>(u.begin(),u.end()));}
  for(int t=0;t<60&&C.size();t++){auto D=C[rnd(C.size())];shuffle(D.begin(),D.end(),R);sets[min<size_t>(8,D.size())]++;
   if(!clean(L,D))bad++;if(!graceful(take(L,D)))bad++;vector<int> pos,cp;Line P=clone(L,D,pos,cp);if(!graceful(P)||!clean(P,cp)||take(P,cp)!=L)bad++;
   for(int s=0;s<15;s++){auto E=C[rnd(C.size())];for(int&x:E)x=pos[x];prs++;if(!clean(P,E)||!graceful(take(P,E)))bad++;}}}
 printf("seed %s: lines %ld (mean %ld, max %ld dots), irreducible clean pairs %ld, sets tested by size",v[1],nl,sum/max(1L,nl),mxd,irr2);for(int i=1;i<9;i++)printf(" %ld",sets[i]);printf(", (D,E) pairs %ld, violations %ld\n",prs,bad);}
