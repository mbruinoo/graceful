// Section 8: which trees can also be trees of Lapierre and McGuinness 2015? Every word, every x (caterpillars; or
// x = last spine node for class K), every connected set S of at most 4 nodes (S = the nodes of their inner tree H
// inside A, possibly none). Written from the paper (Theorems 1.2 and 3.1, T with even or quasi-even degree sequence).
// Usage: common_lm nmin nmax   prints how many (word,x,S) pass
//   weak   : the conditions used by hand in section 8 (amounts of edges, all leaves outside H equally deep)
//   full   : also the paper's parity conditions
#include "lab.h"
#include <set>
#include <cstring>
static bool SPINEEND;
struct R{bool weak,full;};
static R test(const Tree&t,int x,const vector<char>&inS,int thm,bool yInH){ // y is a node outside A joined to x
 R r{false,false};int n=t.n;int cs=0;for(char c:inS)cs+=c;
 auto deg=[&](int v){return (int)t.ad[v].size()+(v==x);};
 int odd=0,one=0;bool fullok=true;
 if(yInH&&cs&&!inS[x])return r; // H is connected
 for(int v=0;v<n;v++)if(inS[v]){int h=(v==x&&yInH);for(int u:t.ad[v])h+=inS[u];int mu=deg(v)-h;
  if(thm==1){if(mu<1)return r;if(mu<2)one++;}else{if(h>=2&&mu<2*(h-1))return r;}
  if(mu%2)odd++;}
 if(one>1)return r;if(odd>1)fullok=false;
 // levels outside H
 vector<int> lev(n,-1),q;int base=0;
 if(cs){for(int v=0;v<n;v++)if(inS[v]){lev[v]=0;q.push_back(v);}}else{lev[x]=0;q.push_back(x);} // S empty: depth of x unknown, shift free
 (void)base;for(size_t i=0;i<q.size();i++)for(int u:t.ad[q[i]])if(lev[u]<0){lev[u]=lev[q[i]]+1;q.push_back(u);}
 int D=-1;for(int v=0;v<n;v++)if(!inS[v]&&v!=x&&t.ad[v].size()==1){if(D<0)D=lev[v];else if(D!=lev[v])return r;}
 r.weak=true;
 // parity: a node outside H, not a leaf, above the last but one level has an even number of edges
 if(cs){if(D<0)D=1000; // only x can end the attached part
  for(int v=0;v<n;v++)if(!inS[v]&&deg(v)>1){if(lev[v]>=D)fullok=false;else if(lev[v]<D-1&&deg(v)%2)fullok=false;}
  if(D==1000){/* no leaf seen: depth free, every node even or x the only odd one at the last but one level */fullok=fullok||false;}
 }else{for(int v=0;v<n;v++)if(deg(v)>1){if(lev[v]<D-1&&deg(v)%2)fullok=false;}}
 r.full=fullok;return r;}
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]);for(int mode=0;mode<2;mode++)for(int n=a;n<=b;n++){ll words=0;set<string> W,F;string w;function<void(int,int)> go=[&](int left,int z){if(!left){words++;Tree t=wtree(w);int L=w.size();
   vector<int> xs;if(mode)xs={t.sp[L-1]};else for(int i=0;i<t.n;i++)xs.push_back(i);
   for(int x:xs){set<vector<char>> seen;vector<vector<char>> st;vector<char> e(t.n,0);st.push_back(e);for(int i=0;i<t.n;i++){auto f=e;f[i]=1;if(seen.insert(f).second)st.push_back(f);}
    for(size_t i=0;i<st.size();i++){auto s=st[i];int k=0;for(char q:s)k+=q;if(k&&k<4)for(int u=0;u<t.n;u++)if(s[u])for(int y:t.ad[u])if(!s[y]){auto f=s;f[y]=1;if(seen.insert(f).second)st.push_back(f);}
     for(int th=1;th<=2;th++)for(int y=0;y<2;y++){R r=test(t,x,s,th,y);if(r.weak){W.insert(w);}if(r.full)F.insert(w);}}}
   return;}
  for(int k=0;k<(mode?3:2);k++){if((k==0&&z==2)||k+1>left)continue;w.push_back('0'+k);go(left-k-1,k?0:z+1);w.pop_back();}};go(n,0);
  printf("%s n=%d words %lld weak %zu full %zu  ",mode?"K, x=b    ":"caterpillar",n,words,W.size(),F.size());int k=0;for(auto&s:W)if(k++<6)printf("%s%s ",s.c_str(),F.count(s)?"*":"");puts("");fflush(stdout);}}
