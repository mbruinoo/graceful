// solve.h: tree of a lobster word; parity and balance test; complete randomized search for an alpha-labelling with prescribed places.
// Places on the two sides (side 0 = side of the first spine node); an alpha-labelling = both sides filled, sums of the n-1 edges are 0..n-2.
#pragma once
struct Demand{int k=0,v[70],p[70];void add(int a,int b){v[k]=a;p[k++]=b;}};
struct Tree{int n=0;vector<int> sp;vector<vector<int>> ad;vector<int> side,deg,twin;int sz[2]={0,0};vector<pair<int,int>> ed;
 int nw(int par){int x=n++;ad.push_back({});side.push_back(par<0?0:1-side[par]);twin.push_back(-1);if(par>=0){ad[par].push_back(x);ad[x].push_back(par);}return x;}
 Tree(const string&w){int pr=-1;for(char c:w){int s=nw(pr);sp.push_back(s);pr=s;if(c=='1')nw(s);if(c=='2')nw(nw(s));if(c=='3'){int m=nw(s);int a=nw(m),b=nw(m);twin[b]=a;}}fin();}
 void fin(){for(int i=0;i<n;i++){deg.push_back(ad[i].size());sz[side[i]]++;for(int j:ad[i])if(side[i]==0)ed.push_back({i,j});}}
 // necessary conditions: exact weighted sum (balance) in range, and parity when it is determined
 // Forcing at an end of both sides (place 0, or the last places): a fixed leaf on the extreme place has its neighbour y on the extreme place
 // (that edge has the extreme sum); if y has exactly two neighbours, the other one is on the next place (the next sum has no other edge).
 // reason: 0 allowed, 1 excluded by parity, 2 excluded otherwise (two nodes forced onto one place, a node onto two, or balance out of range)
 bool allowed(const Demand&d)const{return reason(d)==0;}
 int reason(Demand d)const{auto fix=[&](int y,int e){for(int j=0;j<d.k;j++)if(d.v[j]==y)return d.p[j]==e;d.add(y,e);return true;};
  if(n>=4)for(int i=0,k=d.k;i<k;i++){int x=d.v[i],s=side[x];if(deg[x]!=1)continue;for(int top=0;top<2;top++){if(d.p[i]!=(top?sz[s]-1:0)||sz[s]<2)continue;int y=ad[x][0];if(!fix(y,top?sz[1-s]-1:0))return 2;
    // chain: as long as the last forced node has exactly two neighbours, the other one takes the next sum (places 0,0,1,1,2,2,... from that end)
    int pr=x,cu=y,k2=1;while(deg[cu]==2){int z=ad[cu][0]==pr?ad[cu][1]:ad[cu][0];int e=(k2+1)/2;int S=side[z];if(e>=sz[S]||!fix(z,top?sz[S]-1-e:e))return 2;pr=cu;cu=z;k2++;}}}
  long target=(long)(n-1)*(n-2)/2,lo=0,hi=0;int par=0;bool det=true;
  for(int s=0;s<2;s++){vector<char> fx(n,0);vector<char> us(sz[s],0);for(int i=0;i<d.k;i++)if(side[d.v[i]]==s){if(d.p[i]<0||d.p[i]>=sz[s]||us[d.p[i]])return 2;fx[d.v[i]]=1;us[d.p[i]]=1;long x=(long)deg[d.v[i]]*d.p[i];lo+=x;hi+=x;par+=x&1;}
   vector<int> g,pl;for(int i=0;i<n;i++)if(side[i]==s&&!fx[i])g.push_back(deg[i]);for(int p=0;p<sz[s];p++)if(!us[p])pl.push_back(p);sort(g.begin(),g.end());int m=g.size(),o=0;long sum=0;
   for(int i=0;i<m;i++){hi+=(long)g[i]*pl[i];lo+=(long)g[m-1-i]*pl[i];o+=g[i]&1;sum+=pl[i];}if(o==m)par+=sum&1;else if(o!=0)det=false;}
  if(target<lo||target>hi)return 2;if(det&&((par^target)&1))return 1;return 0;}
};
struct Solver{const Tree&t;mt19937&rng;U left;int A,B,n;vector<int> pl;int at[2][64];vector<char> res;
 Solver(const Tree&t,mt19937&r,U b):t(t),rng(r),left(b),A(t.sz[0]),B(t.sz[1]),n(t.n),pl(t.n,-1),res(t.n+2,0){memset(at,-1,sizeof at);}
 // place x on p; every edge it closes must have a sum in [lo,hi] not yet reserved. undo list of sums
 bool put(int x,int p,vector<int>&un,int lo,int hi){int s=t.side[x];if(p<0||p>=t.sz[s]||at[s][p]>=0||pl[x]>=0)return false;at[s][p]=x;pl[x]=p;un.push_back(~x);
  for(int y:t.ad[x])if(pl[y]>=0){int q=p+pl[y];if(q<lo||q>hi||res[q])return false;res[q]=1;un.push_back(q);}return true;}
 void undo(vector<int>&un){while(!un.empty()){int e=un.back();un.pop_back();if(e<0){int x=~e;at[t.side[x]][pl[x]]=-1;pl[x]=-1;}else res[e]=0;}}
 void opts(int s,vector<array<int,3>>&o){for(int a=max(0,s-B+1);a<A&&a<=s;a++){int b=s-a,u=at[0][a],v=at[1][b];if(u>=0&&v>=0)continue;
   if(u>=0){for(int y:t.ad[u])if(pl[y]<0&&(t.twin[y]<0||pl[t.twin[y]]>=0))o.push_back({y,b,-1});}
   else if(v>=0){for(int y:t.ad[v])if(pl[y]<0&&(t.twin[y]<0||pl[t.twin[y]]>=0))o.push_back({y,a,-1});}
   else for(auto&e:t.ed)if(pl[e.first]<0&&pl[e.second]<0){int x=e.first,y=e.second;if((t.twin[x]>=0&&pl[t.twin[x]]<0)||(t.twin[y]>=0&&pl[t.twin[y]]<0))continue;o.push_back({x,a,y});}}}
 int rec(int lo,int hi){while(lo<=hi&&res[lo])lo++;while(hi>=lo&&res[hi])hi--;if(lo>hi)return 1;if(!left)return -1;left--;
  // an empty place must still be able to take a sum
  for(int a=0;a<A;a++)if(at[0][a]<0&&(a+B-1<lo||a>hi))return 0;for(int b=0;b<B;b++)if(at[1][b]<0&&(b+A-1<lo||b>hi))return 0;
  vector<array<int,3>> o,q;opts(lo,o);int s=lo;if(o.empty())return 0;if(hi>lo&&o.size()>1){opts(hi,q);if(q.empty())return 0;if(q.size()<o.size()){o.swap(q);s=hi;}}
  shuffle(o.begin(),o.end(),rng);vector<int> un;for(auto&e:o){bool ok;if(e[2]<0)ok=put(e[0],e[1],un,lo,hi);else ok=put(e[0],e[1],un,lo,hi)&&put(e[2],s-e[1],un,lo,hi);
   if(ok&&!res[s])ok=false;if(ok){int z=rec(lo,hi);if(z)return z;}undo(un);}return 0;}
};
static bool verify(const Tree&t,const vector<int>&pl,const Demand&d){vector<char> a(t.sz[0],0),b(t.sz[1],0),s(t.n,0);for(int i=0;i<t.n;i++){auto&c=t.side[i]?b:a;if(pl[i]<0||pl[i]>=(int)c.size()||c[pl[i]])return false;c[pl[i]]=1;}
 for(auto&e:t.ed){int q=pl[e.first]+pl[e.second];if(q>t.n-2||s[q])return false;s[q]=1;}for(int i=0;i<d.k;i++)if(pl[d.v[i]]!=d.p[i])return false;return true;}
// 1 found (tested from the definition), 0 impossible (complete), -1 budget used up
static int solve(const Tree&t,const Demand&d,mt19937&rng,U budget,vector<int>*out=0){
 if(t.n==1)return 1;U b=min<U>(2000,budget),spent=0;for(;;){Solver s(t,rng,b);vector<int> un;bool ok=true;for(int i=0;i<d.k&&ok;i++){if(s.pl[d.v[i]]>=0){if(s.pl[d.v[i]]!=d.p[i])ok=false;continue;}ok=s.put(d.v[i],d.p[i],un,0,t.n-2);}
  if(!ok)return 0;int z=s.rec(0,t.n-2);if(z==1){if(!verify(t,s.pl,d)){fprintf(stderr,"BAD LABELLING\n");abort();}if(out)*out=s.pl;return 1;}if(z==0)return 0;spent+=b;if(spent>=budget)return -1;if(spent>20*b)b*=8;b=min<U>(b,budget-spent);if(!b)return -1;}
}
