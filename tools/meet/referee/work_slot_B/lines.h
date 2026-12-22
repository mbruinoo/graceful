// Referee B's own code, from the definitions only. A half-comb word: digits = leaves on spine nodes, every second digit 0.
// Throat line of a word: colour of x on the left, slots 0.. from outside; other colour on the right, distance to the throat 1..
// A node is described by d = its distance to the throat (1 = beside it). Bracket u-v has length d(u)+d(v)-1. All lengths 1..n-1 once.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef array<U,32> Tab; // Tab[slot of x] = set of depths (d-1) of last spine node
struct Lines{ string w;int k,n,o,c,want=-1,wantd=-1;Tab T;bool stop=false,first=false;vector<int>sol,cur;
 void leaves(int i,int left,int dmax,U A,U B,U L){ // A: free distances in x's colour, B: other, L: used lengths; leaves of spine node i, decreasing distance
  if(stop)return; if(!left){spine(i+1,A,B,L);return;}
  U&F=(i%2)?A:B; int di=cur[0*i+pos(i)]; U f=F&((1ull<<dmax)-1);
  while(f){int b=63-__builtin_clzll(f);f^=1ull<<b;int len=di+b+1-1;if(L>>len&1)continue;U a2=A,b2=B;(i%2?a2:b2)^=1ull<<b;cur.push_back(b+1);leaves(i,left-1,b,a2,b2,L|1ull<<len);cur.pop_back();}}
 vector<int>off;int pos(int i){return off[i];}
 void spine(int i,U A,U B,U L){ if(stop)return; if(i==k){int s=o-cur[0],e=cur[off[k-1]]-1;if(!(T[s]>>e&1)){T[s]|=1ull<<e;} if(first){sol=cur;stop=true;} return;}
  U f=(i%2)?B:A; int pd=i?cur[off[i-1]]:0;
  while(f){int b=__builtin_ctzll(f);f&=f-1; if(i==0&&want>=0&&o-(b+1)!=want)continue; if(i==k-1&&wantd>=0&&b!=wantd)continue; int len=pd+b; if(i&&(L>>len&1))continue;
   U a2=A,b2=B;(i%2?b2:a2)^=1ull<<b;cur.push_back(b+1);leaves(i,w[i]-'0',i%2?o:c,a2,b2,i?L|1ull<<len:L);cur.pop_back();}}
 Lines(string w_,int s=-1,int d=-1,bool one=false):w(w_),want(s),wantd(d),first(one){k=w.size();n=o=c=0;for(int i=0;i<k;i++){off.push_back(n);int a=w[i]-'0';n+=1+a;(i%2?c:o)++;(i%2?o:c)+=a;}T.fill(0);cur.clear();spine(0,(1ull<<o)-1,(1ull<<c)-1,1);}
};
inline int nn(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
// all half-comb words with at most E nodes; f=1: first letter may carry leaves
inline void words(int E,int q,vector<string>&out){for(int f=0;f<2;f++){function<void(string,int)>go=[&](string w,int m){if(w.size()&&(f==0||w[0]!='0'||w.find_first_not_of('0')==string::npos||true))out.push_back(w);int isF=(w.size()%2)!=(size_t)f;for(int a=0;a<=(isF?q:0);a++)if(m+1+a<=E)go(w+char('0'+a),m+1+a);};go("",0);}sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());}
