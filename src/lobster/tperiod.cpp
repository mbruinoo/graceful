// tperiod.cpp: tail words w and w+ (4 more body steps = 8 more nodes, 4 per side). Is "allowed" (solve.h) the same for (w,p,q), (w+,p,q) when q < G-4,
// and for (w,p,q), (w+,p,q+4) when q >= 4 (p <= 5)?
// And, for p <= 2 and every q >= 4: does "(w,p,q) allowed" imply that (w+,p,q) and (w+,p,q+4) are allowed? (This is the form used in TAILS.md.)
//     usage: tperiod N1 N2
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
#include "solve.h"
static int nodes(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
int main(int c,char**v){vector<string> en{""};for(size_t i=0;i<en.size();i++)if(en[i].size()<3)for(char l='0';l<'3';l++)en.push_back(en[i]+l);
 for(int n=atoi(v[1]);n<=atoi(v[2]);n++){long as=0,bad=0;for(int b=0;b<2;b++)for(auto&a:en)for(auto&e:en)for(int k=4;;k++){string m,m2;for(int i=0;i<k+4;i++){char ch=((i+b)&1)?'2':'0';if(i<k)m+=ch;m2+=ch;}string w=a+m+e,w2=a+m2+e;int s=nodes(w);if(s>n)break;if(s<n||w.find("000")!=string::npos)continue;Tree g(w),h(w2);int L=w.size(),G=g.sz[(L-1)&1];
   auto al=[&](const Tree&t,int p,int q){if(p==q&&(L&1))return false;Demand d;d.add(t.sp[0],p);d.add(t.sp.back(),q);return t.allowed(d);};
   for(int p=0;p<=5;p++)for(int q=0;q<G;q++){bool x=al(g,p,q);if(q<G-4){as++;bad+=x!=al(h,p,q);}if(q>=6){as++;bad+=x!=al(h,p,q+4);}if(x&&p<=2&&q>=4){as+=2;bad+=!al(h,p,q);bad+=!al(h,p,q+4);}}}
  printf("n=%d compared %ld different %ld\n",n,as,bad);}}
