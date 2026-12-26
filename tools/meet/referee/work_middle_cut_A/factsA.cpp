// F2, F3 on all words of 19..22 nodes (F3 on all shorter too); Lemma 1 on words of 20..27 nodes; how often the hypothesis "not parity-type" is needed
#include "lab.h"
int main(){int m7=99,m6=99;ll w3=0,b3=0;function<void(string)> go=[&](string w){int k=sz(w);if(k>22||!K(w))return;if(k){for(int s=0;s<2;s++){int a=cnt(w,s,0),b=cnt(w,s,1);w3++;if(b>2*a+1||a>2*b+1)b3++;}
  if(k>=19){int L=(w.size()-1)&1;for(int s=0;s<2;s++){int z=cnt(w,0,s);if(s==0||s==L)m7=min(m7,z);m6=min(m6,z);}}}for(char c='0';c<'3';c++)go(w+c);};go("");
 printf("F2: smallest side with a spine end %d, smallest side %d (19..22 nodes, all words). F3: %lld words with side, %lld against\n",m7,m6,w3,b3);
 for(int n=20;n<=27;n++){mt19937 r(n);ll words=0,ex=0,odd=0;string e;for(int it=0;it<40000;it++){string w;static const vector<string>P={"1","20","02","0","2"};string p=P[r()%3];bool mix=it%4==0;while(sz(w)<n)w+=mix||r()%8==0?string(1,char('0'+r()%3)):p;while(sz(w)>n)w.erase(r()%w.size(),1);if(sz(w)!=n||!K(w))continue;words++;int L=(w.size()-1)&1,A=cnt(w,0,0),C=cnt(w,0,L);bool pt=ptype(w);
   for(int a=0;a<A;a++)for(int c=0;c<C;c++)if((lowT(a,c,!L)||lowT(A-1-a,C-1-c,!L))&&excluded(w,a,c)){ex++;if(!pt){odd++;e=w;}}}
  printf("Lemma 1, %d nodes: words %lld, excluded pairs of T %lld, in words not parity-type %lld %s\n",n,words,ex,odd,e.c_str());}
 // need for the hypothesis: pieces that ARE parity-type
 ll all=0,none=0;string e;for(string x:{"1111111111111","11111111111111","2020202020202","0202020202020","20202020202020","020202020202020"})for(string y:{"1111111111111","11111111111111","2020202020202","0202020202020","20202020202020","02020202020202"}){string w=x+y;if(!K(w)||sz(x)<25||sz(y)<25)continue;int L=(w.size()-1)&1,sx=(x.size()-1)&1,ls=(y.size()-1)&1,A=cnt(x,0,0),z=cnt(x,0,sx);
  for(int de=0;de<8;de++)for(int ep=0;ep<8;ep++){if((!de&&ep>=5)||(!ep&&de>=5))continue;all++;bool any=false;for(int d=0;d<=5;d++)if(lowT(de,d,!sx)&&lowT(d,ep,!ls)&&!excluded(x,A-1-de,z-1-d)&&!excluded(y,d,ep))any=true;if(!any){none++;if(e.empty())e=x+"|"+y+" delta "+to_string(de)+" eps "+to_string(ep);}}(void)L;}
 printf("parity-type pieces: %lld (delta,eps) asked, no d in 0..5 allowed: %lld, first %s\n",all,none,e.c_str());}
