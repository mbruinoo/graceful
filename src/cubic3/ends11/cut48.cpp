// ./cut48 ALPHA LMAX QTOP QW : the same step for the one pair (4,8), odd number of letters, left out of the walk.
// ./cut ALPHA LMAX QTOP : the step for a far end q >= 6.  For every p<=4, every q in 6..QTOP, both length parities and every
// beginning, some prefix x of 1..LMAX letters has a labelling with first spine node on p and last spine node d<=4 below the
// top, such that (d, q-g) is a pair of D (g = nodes of x on the colour of the word's last spine node).
#include "../solve.h"
int main(int c,char**v){string al=v[1];int LMAX=atoi(v[2]),QT=atoi(v[3]),QW=atoi(v[4]);
 map<tuple<string,int,int>,int>memo;
 auto row=[&](const string&x,int p,int d)->bool{auto k=make_tuple(x,p,d);auto it=memo.find(k);if(it!=memo.end())return it->second;Tree t(x,false);Search s(t);int ok=0;if(p<t.N[t.col[t.first]])for(int r=0;r<20&&!ok;r++){int z=s.run(p,d,2000,1,r);ok=z==1;if(z==0)break;}return memo[k]=ok;};
 long fails=0,checked=0;int longest=0;
 for(int pi=0;pi<1;pi++)for(int p=4;p<5;p++)for(int q=8;q<=8;q++){
  function<void(string)>go=[&](string x){checked++;Tree t(x,false);int m=x.size();
    int colw=pi;                                   // colour of the word's last spine node
    int g=t.N[colw];if(g<=q){int Q=q-g;for(int d=0;d<=QW;d++){int colrest=m&1;/* colour of the rest's first node */
         bool sameAsLast=colrest==colw;if(sameAsLast&&d==Q)continue;if(min(d,Q)==0&&max(d,Q)<5)continue;if(min(d,Q)>4)continue;if(d>4&&Q>QW)continue;if(row(x,p,d)){longest=max(longest,t.n);return;}}}
    if((int)x.size()>=LMAX){fails++;printf("OPEN pi=%d p=%d q=%d prefix %s\n",pi,p,q,x.c_str());return;}
    for(char ch:al)go(x+ch);};
  for(char ch:al)go(string(1,ch));}
 printf("cut %s: prefixes visited %ld, open %ld, longest prefix used %d nodes\n",al.c_str(),checked,fails,longest);}
