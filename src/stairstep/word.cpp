// word.cpp lamlo lamhi runs seed: carries out the proof of the wide-margin theorem jump by jump on random inner trees (R = lam, L random >= 0), checking every jump from the definition.
// random tree -> push right -> word -> bubble sort -> lam at slot 0, lam-1 at slot 1, ... (all slots on O)
#include <bits/stdc++.h>
using namespace std; int l,L,R; vector<int> pos; long jumps=0,bad=0;
int sl(int x){return x<0||x>=l?l:x;}
bool tree(){vector<int>p(l+1);iota(p.begin(),p.end(),0);auto f=[&](int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;};for(int d=1;d<=l;d++){if(pos[d]<-L||pos[d]+d>l-1+R)return 0;int a=f(sl(pos[d])),b=f(sl(pos[d]+d));if(a==b)return 0;p[a]=b;}return 1;}
void jump(int d,int x){if(pos[d]==x)return;pos[d]=x;jumps++;if(!tree())bad++;}
vector<int> own,par; void orient(){own.assign(l+1,0);par.assign(l+1,-1);vector<vector<pair<int,int>>>g(l+1);for(int d=1;d<=l;d++){int a=sl(pos[d]),b=sl(pos[d]+d);g[a].push_back({b,d});g[b].push_back({a,d});}vector<int>q{l};vector<char>s(l+1);s[l]=1;for(size_t h=0;h<q.size();h++)for(auto&e:g[q[h]])if(!s[e.first])s[e.first]=1,par[e.first]=q[h],own[e.first]=e.second,q.push_back(e.first);}
int topslot(int v){int m=v;for(int z=l-1;z>v;z--){int y=z;while(y!=l&&y!=v)y=par[y];if(y==v)return z;}return m;}
void pushright(){bool ch=1;while(ch){ch=0;orient();for(int v=0;v<l&&!ch;v++){int u=topslot(v),g=own[v];if(pos[g]!=u){jump(g,u);ch=1;}}}}
vector<int> w; // word: w[v] = length at slot v; pos[w[v]]=v
void trade(int v){int k=w[v],g=w[v+k];if(!(g>k)){bad++;return;}jump(g,v);jump(k,v+k);swap(w[v],w[v+k]);}
// arrange(k, target): make the word equal to target, both having the same order of the lengths > k. Uses lengths <= k only.
void arrange(int k,const vector<int>&t);
void pass(int k,bool right){ // move k one place right (or left) in the order of lengths >= k
  vector<int> big;for(int x:w)if(x>=k)big.push_back(x);int i=find(big.begin(),big.end(),k)-big.begin();
  if(right){vector<int>t(big.begin(),big.begin()+i+1);for(int s=1;s<k;s++)t.push_back(s);t.insert(t.end(),big.begin()+i+1,big.end());arrange(k-1,t);trade(i);}
  else{ // reverse of a trade: ... g, small, k ...  ->  k, small, g
    vector<int>t(big.begin(),big.begin()+i);for(int s=1;s<k;s++)t.push_back(s);t.insert(t.end(),big.begin()+i,big.end());arrange(k-1,t);int v=i-1,g=w[v];jump(k,v);jump(g,v+k);swap(w[v],w[v+k]);}}
void arrange(int k,const vector<int>&t){if(k==0){if(w!=t)bad++;return;}while(1){int a=0,b=0;for(int x:w){if(x==k)break;a+=x>k;}for(int x:t){if(x==k)break;b+=x>k;}if(a==b)break;pass(k,a<b);}arrange(k-1,t);}
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]),runs=atoi(v[3]);mt19937 g(atoi(v[4]));int done=0;long mx=0;for(int r=0;r<runs;r++){l=lo+g()%(hi-lo+1);L=g()%(l+1);R=l;pos.assign(l+1,0);
   while(1){vector<int>p(l+1);iota(p.begin(),p.end(),0);auto f=[&](int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;};vector<int>lab(l);iota(lab.begin(),lab.end(),1);shuffle(lab.begin(),lab.end(),g);bool ok=1;for(int d:lab){vector<int>o;for(int x=-L;x+d<=l-1+R;x++)if(f(sl(x))!=f(sl(x+d)))o.push_back(x);if(o.empty()){ok=0;break;}pos[d]=o[g()%o.size()];p[f(sl(pos[d]))]=f(sl(pos[d]+d));}if(ok)break;}
   long j0=jumps;pushright();orient();w.assign(own.begin(),own.begin()+l);vector<int>t(l);for(int i=0;i<l;i++)t[i]=l-i;
   arrange(l,t);if(w==t&&tree())done++;mx=max(mx,jumps-j0);}
 printf("lam %d..%d: %d of %d reached the sorted word, %ld jumps, %ld bad, longest run %ld\n",lo,hi,done,runs,jumps,bad,mx);}
