// exact.cpp: exact search for a labelling with a gap every arc passes over, from the definition.  Input lines: MODE s  then per spine node: K m a1..am
// MODE R: x1 on slot 0 and the last spine node beside the gap (a ring).  MODE F: no node pinned (any alpha-labelling).
// Output: 1 / 0 (exhausted) / ? (node limit).   Usage: ./exact LIMIT < in
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<int> V;
int n,A;long long lim,cnt;struct Key{int side,par,cap,same;};vector<Key> k;V pos;unsigned long long used,lens;int fixedpos[64];
bool cover(){ // every free slot becomes a leaf of a key on the other side
  if(++cnt>lim)return false;
  unsigned long long freeS=((n==64?0:(1ull<<n))-1)&~used;if(!freeS)return true;
  static thread_local int c[64];int opt[64]={0};int best=99,bs=-1,bl=-1;
  for(int s=0;s<n;s++)if(freeS>>s&1){int o=0;for(size_t i=0;i<k.size();i++)if(k[i].cap&&(k[i].side!=(s>=A))){int l=abs(s-pos[i]);if(!(lens>>l&1)){o++;opt[l]++;}}
    if(!o)return false;if(o<best){best=o;bs=s;}}
  for(int l=1;l<n;l++)if(!(lens>>l&1)){if(!opt[l])return false;if(opt[l]<best){best=opt[l];bs=-1;bl=l;}}
  for(size_t i=0;i<k.size();i++)if(k[i].cap){
    if(bs>=0){if(k[i].side==(bs>=A))continue;int l=abs(bs-pos[i]);if(lens>>l&1)continue;
      used|=1ull<<bs;lens|=1ull<<l;k[i].cap--;bool r=cover();used&=~(1ull<<bs);lens&=~(1ull<<l);k[i].cap++;if(r)return true;}
    else{int s=k[i].side?pos[i]-bl:pos[i]+bl;if(s<0||s>=n||(used>>s&1)||(s>=A)==k[i].side)continue;
      used|=1ull<<s;lens|=1ull<<bl;k[i].cap--;bool r=cover();used&=~(1ull<<s);lens&=~(1ull<<bl);k[i].cap++;if(r)return true;}}
  return false;}
bool place(size_t i){
  if(cnt>lim)return false;if(i==k.size())return cover();
  int lo=k[i].side?A:0,hi=k[i].side?n:A;if(fixedpos[i]>=0){lo=fixedpos[i];hi=lo+1;if((lo>=A)!=k[i].side)return false;}
  if(k[i].same>=0)lo=max(lo,pos[k[i].same]+1);
  for(int s=lo;s<hi;s++)if(!(used>>s&1)){int l=0;if(k[i].par>=0){l=abs(s-pos[k[i].par]);if(lens>>l&1)continue;}
    used|=1ull<<s;if(l)lens|=1ull<<l;pos[i]=s;bool r=place(i+1);used&=~(1ull<<s);if(l)lens&=~(1ull<<l);if(r)return true;}
  return false;}
int main(int c,char**v){lim=c>1?atoll(v[1]):1000000000;char M;int s;
  while(scanf(" %c %d",&M,&s)==2){k.clear();int cs[2]={0,0};vector<V> ar(s);
    for(int i=0;i<s;i++){int K,m;if(scanf("%d %d",&K,&m)!=2)return 1;ar[i].resize(m);for(int&x:ar[i])if(scanf("%d",&x)!=1)return 1;sort(ar[i].begin(),ar[i].end());
      cs[i&1]++;cs[!(i&1)]+=K+m;for(int x:ar[i])cs[i&1]+=x;k.push_back({i&1,i-1,K,-1});}
    for(int i=0;i<s;i++)for(size_t j=0;j<ar[i].size();j++)k.push_back({!(i&1),i,ar[i][j],(j&&ar[i][j]==ar[i][j-1])?(int)k.size()-1:-1});
    A=cs[0];n=A+cs[1];if(n>62)return 2;pos.assign(k.size(),0);used=lens=0;cnt=0;for(int&x:fixedpos)x=-1;
    if(M=='R'){fixedpos[0]=0;if(s>1)fixedpos[s-1]=(s&1)?A-1:A;}
    bool r=place(0);puts(r?"1":cnt>lim?"?":"0");fflush(stdout);}
}
