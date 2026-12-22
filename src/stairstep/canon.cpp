// canon.cpp lam mask samples seed [arb]: jumps only to the safe seats (mask bits: 1 0~c, 2 (l-1-c)~(l-1), 4 (c-1)~O, 8 (l-c)~O).
// start: random spanning tree on slots 0..l-1 + O; arb=1: lengths 1..l pasted on at random; arb=0: true lengths, margins l each side (random tree by random order).
#include <bits/stdc++.h>
using namespace std; int l,mask; typedef vector<array<signed char,2>> S; 
int comp(const S&s,int c,vector<char>&in){ // component of slots not joined to O without edge c
  vector<int> p(l+1);iota(p.begin(),p.end(),0);function<int(int)> f=[&](int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;};for(int d=1;d<=l;d++)if(d!=c)p[f(s[d][0])]=f(s[d][1]);in.assign(l+1,0);int r=f(l);for(int i=0;i<l;i++)in[i]=f(i)!=r;return 0;}
bool goal(const S&s){vector<char>in;comp(s,l,in);return in[0]||((mask&10)&&in[l-1]);}
int main(int c,char**v){l=atoi(v[1]);mask=atoi(v[2]);long N=atol(v[3]);mt19937 g(atoi(v[4]));int arb=c>5?atoi(v[5]):1;map<int,long>H;int shown=0;
 for(long t=0;t<N;t++){S s(l+1);vector<int>p(l+1);iota(p.begin(),p.end(),0);auto f=[&](int x){while(p[x]!=x)x=p[x];return x;};
  if(arb){vector<int>lab(l);iota(lab.begin(),lab.end(),1);shuffle(lab.begin(),lab.end(),g);int k=0;while(k<l){int a=g()%(l+1),b=g()%(l+1);if(f(a)==f(b))continue;p[f(a)]=f(b);s[lab[k]]={(signed char)a,(signed char)b};k++;}}
  else{vector<int>lab(l);iota(lab.begin(),lab.end(),1);shuffle(lab.begin(),lab.end(),g);bool ok=1;for(int d:lab){vector<array<signed char,2>>o;for(int x=-l;x<=l-1;x++){int a=x<0?l:x,b=x+d>=l||x+d<0?l:x+d;if(f(a)!=f(b))o.push_back({(signed char)a,(signed char)b});}if(o.empty()){ok=0;break;}s[d]=o[g()%o.size()];p[f(s[d][0])]=f(s[d][1]);}if(!ok){t--;continue;}}
  if(goal(s)){H[0]++;continue;}
  set<S> seen{s};vector<S> q{s};vector<int>d{0};int r=-1;for(size_t h=0;h<q.size()&&r<0&&q.size()<400000;h++){for(int e=1;e<l&&r<0;e++){vector<char>in;comp(q[h],e,in);int T[4][2]={{0,e},{l-1-e,l-1},{e-1,l},{l-e,l}};for(int k=0;k<4;k++)if(mask>>k&1){int a=T[k][0],b=T[k][1];if(in[a]==in[b])continue;S n=q[h];n[e]={(signed char)a,(signed char)b};if(!seen.insert(n).second)continue;q.push_back(n);d.push_back(d[h]+1);if(goal(n)){r=d.back();break;}}}}
  H[r]++;if(r<0&&shown++<3){printf("  fail (seen %zu):",q.size());for(int e=l;e;e--){char A[9],B[9];sprintf(A,s[e][0]==l?"O":"%d",s[e][0]);sprintf(B,s[e][1]==l?"O":"%d",s[e][1]);printf(" %d:%s~%s",e,A,B);}puts("");}}
 printf("lam %d mask %d arb %d:",l,mask,arb);for(auto&x:H)printf(" %d:%ld",x.first,x.second);puts("");}
