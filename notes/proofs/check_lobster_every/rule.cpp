// rule: tests of section 2 (tied, stiff) against the count itself (reason() of src/lobster/solve.h, the whole tree), and of the Cut lemma.   rule N seed
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "../../../src/lobster/solve.h"
static mt19937 g(1);
static bool ex(const string&w,int p,int q){Tree t(w);Demand d;d.add(t.sp[0],p);d.add(t.sp.back(),q);return t.reason(d)==1;}
static int S(const string&w,int end){Tree t(w);return t.sz[t.side[end?t.sp.back():t.sp[0]]];}
// kind of the letters from k0 to the last but one: 1 = all 1/3, 2 = 0,2 in turn, 0 = neither
static int kind(const string&w,int k0){bool I=true,II=true;for(int i=k0;i+1<(int)w.size();i++){if(w[i]!='1'&&w[i]!='3')I=false;if(w[i]!='0'&&w[i]!='2')II=false;if(i>k0&&w[i]==w[i-1])II=false;}return I?1:II?2:0;}
// last letter: 0 free, 1 turns, 2 stiff
static int last(const string&w,int kd){char l=w.back(),p=w[w.size()-2];if(kd==1)return l=='0'?2:l=='2'?0:1;if(p=='2')return l=='0'?1:l=='1'?2:0;return l=='2'?1:l=='0'?2:0;}
static string piece(int L){string w;int k=g()%4;for(int i=0;i<L;i++){char c;bool wild=i<3?g()%2:i==L-1?true:g()%60==0;if(wild||k==3)c='0'+g()%4;else if(k==0)c=g()%2?'1':'3';else if(k==1)c=i&1?'2':'0';else c=i&1?'0':'2';if((w+c).find("000")!=string::npos)c='2';w+=c;}return w;}
int main(int c,char**v){long N=atol(v[1]);g.seed(atoi(v[2]));long tied=0,bad=0,exc=0,flips=0,cuts=0,worst=0;
 for(long z=0;z<N;z++){string w=piece(8+g()%20);int A=S(w,0),B=S(w,1);if(A<14||B<14)continue;int p=g()%4==0?(g()%2?0:A-1):1+g()%(A-2),q=2+g()%(B-4);bool same=(w.size()-1)%2==0;if(same&&(p==q||p==q+1))continue;bool e0=ex(w,p,q),e1=ex(w,p,q+1);exc+=e0;bool extreme=p==0||p==A-1;int kd=kind(w,extreme?3:1);if(!kd){if(e0||e1){bad++;printf("not tied but excluded %s %d %d\n",w.c_str(),p,q);}continue;}tied++;int l=last(w,kd);if(l==0&&(e0||e1)){bad++;printf("free last letter but excluded %s\n",w.c_str());}if(l==1&&e0&&e1){bad++;printf("both excluded %s %d %d\n",w.c_str(),p,q);}flips+=l==1&&e0!=e1;}
 printf("pieces: tied %ld, excluded pairs %ld, last letter turns the verdict %ld, wrong %ld\n",tied,exc,flips,bad);
 // Cut lemma: side z, inner piece begins at letter 0, inner value D fixed; cut after k letters; good = for d=5.. two neighbouring values one suits both pieces, and the outer piece gets a free end
 long sides=0,fail=0;int most=0;for(long r=0;r<N/40;r++){string z;int parts=1+g()%3;for(int i=0;i<parts;i++)z+=piece(8+g()%26);while(z.find("000")!=string::npos)z.replace(z.find("000"),3,"002");int L=z.size();if(L<34)continue;int kd=kind(z,3);if(kd&&last(z,kd)==2)continue;sides++;int A0=5+g()%4,add=3+g()%3,par=g()%2;vector<int> good;for(int k=14+par;k+14<L;k+=2){string m=z.substr(0,k),y=z.substr(k);int A=S(m,0),B=S(m,1),C=S(y,0),E=S(y,1);if(C<2+add+2||A<A0+2)break;/* the sizes of the text */bool ok=false;for(int d=1;d<=2&&!ok;d++){int P=A-1-A0,Q=B-1-d;if(P<1||Q<1||(k%2==1&&P==Q))continue;if(ex(m,P,Q))continue;for(int q=1;q<=2&&!ok;q++)if(d+add<C-1&&q<E-1&&!ex(y,d+add,q))ok=true;}good.push_back(ok);}
   for(int i=0;i+3<(int)good.size();i++){cuts++;int b=0;for(int j=0;j<4;j++)b+=!good[i+j];most=max(most,b);if(b==4){fail++;printf("four bad cuts in a row %s\n",z.c_str());}}}
 printf("Cut lemma: %ld sides, %ld runs of four cuts, most bad ones in a run %d, all four bad %ld\n",sides,cuts,most,fail);return bad||fail;}
