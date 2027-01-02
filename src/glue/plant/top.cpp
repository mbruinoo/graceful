// E_N(T) = numberings of the nodes of T other than the root (root on 0) with different numbers from 1..N whose set of edge lengths is the same set ("consistent").
// Hanging j leaves on the root: L(T v j leaves) = (j+1)! E_(m+j+1), m = edges of T.  Top rule at N: (N+1) E_N >= (N+1-m) E_(N+1), i.e. the top number is free at least as often as an average number.
// All rooted trees with m edges and no leaf at the root, N = m..Nmax.  g++ -O2 -std=c++17 -o top top.cpp; ./top m Nmax [show]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; vector<int> par; int m,NN; vector<long> e; int num[32];
// nodes in preorder; twins (equal leaves with one parent) are numbered in rising order and multiplied back
vector<char> twin; double mult;
void rec(int i,U P,U Q){ if(i>m){if(P==Q)e[63-__builtin_clzll(P)]++;return;} if(__builtin_popcountll(P&~Q)>m-i+1)return; // each number without a length needs a later edge
 int p=num[par[i]];U need=Q&~P; if(__builtin_popcountll(need)>m-i+1)return;
 bool must=__builtin_popcountll(need)==m-i+1, mustQ=__builtin_popcountll(P&~Q)==m-i+1;
 for(int v=twin[i]?num[i-1]+1:1;v<=NN;v++){if(P>>v&1)continue;int d=abs(v-p);if(Q>>d&1)continue;if(must&&!(need>>v&1))continue;U P2=P|1ull<<v;if(mustQ&&!((P2&~Q)>>d&1))continue;num[i]=v;rec(i+1,P2,Q|1ull<<d);}}
int main(int c,char**a){m=atoi(a[1]);NN=atoi(a[2]);bool show=c>3; long trees=0,bad=0,badodd=0;double w=1e9,wo=1e9;string ws,wos;
 // level sequences of rooted trees, one per isomorphism class: canonical by sorted strings
 map<string,int> seen; vector<vector<string>> T(m+2);T[1]={"()"};
 for(int n=2;n<=m+1;n++){function<void(int,int,int,string)> go=[&](int left,int s,int idx,string acc){if(!left){T[n].push_back("("+acc+")");return;}for(int t=min(left,s);t>=1;t--)for(int k=(t==s?idx:0);k<(int)T[t].size();k++)go(left-t,t,k,acc+T[t][k]);};go(n-1,n-1,0,"");}
 for(auto&s:T[m+1]){par.assign(1,-1);vector<int>st={0};vector<int>deg(1,0);bool leaf0=false;for(size_t i=1;i+1<s.size();i++)if(s[i]=='('){par.push_back(st.back());deg[st.back()]++;deg.push_back(1);st.push_back(par.size()-1);}else st.pop_back();
  vector<int>ch(m+1,0);for(int i=1;i<=m;i++)ch[par[i]]++;for(int i=1;i<=m;i++)if(!par[i]&&!ch[i])leaf0=true;if(leaf0)continue;trees++;
  twin.assign(m+1,0);mult=1;int run=1;for(int i=2;i<=m;i++){if(par[i]==par[i-1]&&!ch[i]&&!ch[i-1]){twin[i]=1;mult*=++run;}else run=1;}
  bool odd=true;for(int i=1;i<=m;i++)if(deg[i]%2==0)odd=false;
  e.assign(64,0);rec(1,1,1);double E=0;if(show)printf("%s%s e:",s.c_str(),odd?" ODD":"");
  for(int N=m;N<NN;N++){E+=e[N];if(show)printf(" %ld",e[N]);double r=e[N+1]?(N+1.0)*E/((N+1-m)*(E+e[N+1])):1e9;if(N>m){if(r<1-1e-12){bad++;if(bad<15)printf("\n  below: %s N+1=%d j=%d E %.0f e %ld ratio %.4f\n",s.c_str(),N+1,N-m,E,e[N+1],r);}if(r<w)w=r,ws=s+" N+1="+to_string(N+1);}
   if(odd&&(N+1)%2==0){if(r<1-1e-12){badodd++;printf("\n  BELOW all-odd: %s N+1=%d E %.0f e %ld\n",s.c_str(),N+1,E,e[N+1]);}if(r<wo)wo=r,wos=s+" N+1="+to_string(N+1);}}
  if(show)puts("");}
 printf("m=%d N<=%d trees %ld: top rule below %ld, least %.4f %s; all-odd with N+1 even: below %ld, least %.4f %s\n",m,NN,trees,bad,w,ws.c_str(),badodd,wo,wos.c_str());}
