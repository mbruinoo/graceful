// The Cut lemma of lobster_every_node_B_27dec.md, section 3, against the count itself (excludedPair, the whole piece):
// among the cuts of one parity, at most TWO are bad for any beginning of M and any asked values.
//   cut exhaustive LEN      all side words of LEN letters (read outward from v-hat), h = 3
//   cut random N seed       long sides with a regular stretch and a few changed letters, h = 3, 5 or 23
#include "lib.h"
#include <thread>
#include <atomic>
static atomic<long> sidesDone,cutsBad,two,fail_;
static bool stiffSide(const W&z,int h){int n=z.size();if(n<h+3)return true;bool I=true,II=true;for(int i=h;i<n-1;i++){if(z[i]!='1'&&z[i]!='3')I=false;if(z[i]!='0'&&z[i]!='2')II=false;if(i>h&&z[i]==z[i-1])II=false;}char l=z[n-1],p=z[n-2];return (I&&l=='0')||(II&&((l=='1'&&p=='2')||(l=='0'&&p=='0')));}
static bool bad(const W&z,int s,int k,int D,int u,int base){
  W M=z.substr(s,k-s),Y=z.substr(k);auto m=sides(M),y=sides(Y);int ml=(M.size()-1)&1,yl=(Y.size()-1)&1;
  if((D&&D>m[0]-2)||base+1>m[ml]-2||base+1+u>y[0]-2||y[yl]<((base+u>=5)?4:8))return false;
  for(int d=base;d<=base+1;d++){if(excludedPair(M,m[0]-1-D,m[ml]-1-d))continue;int p=d+u;for(int q:{p>=5?1:5,p>=5?2:6}){if(!yl&&p==q)continue;if(!excludedPair(Y,p,q))return false;}}
  return true;}
static void side(const W&z,int h,int minY){
  if(stiffSide(z,h))return;sidesDone++;
  for(int par=0;par<2;par++){int nb=0;for(int k=h+2;k+minY<=(int)z.size();k++){if(k%2!=par)continue;bool b=false;
      for(int s=0;s<=h-1&&s<=3&&!b;s++)for(int D:{0,3,4}){if(s+(D?1:3)>h)continue;for(int u:{0,1,4,5}){for(int base:{1,2,5})if((b=bad(z,s,k,D,u,base)))break;if(b)break;}if(b)break;}
      nb+=b;}
    cutsBad+=nb;if(nb==2)two++;if(nb>2){if(fail_++<5)printf("MORE THAN TWO bad cuts: %s h=%d parity %d\n",z.c_str(),h,par);}}}
int main(int c,char**v){string mode=v[1];int nt=thread::hardware_concurrency();
  if(mode=="exhaustive"){int L=atoi(v[2]);vector<thread>th;atomic<long>nx{0};for(int j=0;j<nt;j++)th.emplace_back([&]{long i;while((i=nx++)<(1L<<(2*L))){W z;for(int k=0;k<L;k++)z+='0'+((i>>(2*k))&3);if(z.find("000")!=W::npos)continue;side(z,3,3);}});for(auto&x:th)x.join();printf("Cut lemma, all sides of %d letters:",L);}
  else if(mode=="broken"){long N=atol(v[2]);RNG.seed(atoi(v[3]));auto run=[&](int kind,int len,int ph){W z;for(int i=0;i<len;i++)z+=kind==0?(RNG()%2?'1':'3'):((i+ph)%2?'2':'0');return z;};
    for(long r=0;r<N;r++){int h=RNG()%2?3:5;W z;for(int i=0;i<h;i++)z+='0'+RNG()%4;z+=run(RNG()%2,1+RNG()%12,RNG()%2);z+=char('0'+RNG()%4);z+=run(RNG()%2,3+RNG()%12,RNG()%2);z+=char('0'+RNG()%4);if(RNG()%3==0)z+=char('0'+RNG()%4);
      for(size_t at;(at=z.find("000"))!=W::npos;)z[at+2]='2';side(z,h,4);}printf("Cut lemma, two regular stretches:");}
  else{long N=atol(v[2]);RNG.seed(atoi(v[3]));for(long r=0;r<N;r++){int h=(int[]){3,5,23}[RNG()%3];int L=h+8+RNG()%20;int kind=RNG()%3;W z;for(int i=0;i<L;i++){char ch=i<h-1||kind==2||RNG()%40==0||i==L-1||(RNG()%8==0&&i>L-3)?'0'+RNG()%4:kind==0?(RNG()%2?'1':'3'):((i+(int)(r&1))%2?'2':'0');z+=ch;}
      for(size_t at;(at=z.find("000"))!=W::npos;)z[at+2]='2';side(z,h,4);}printf("Cut lemma, long random sides:");}
  printf(" %ld non-stiff sides, %ld bad cuts in all, %ld times exactly two in one parity, %ld times more than two\n",sidesDone.load(),cutsBad.load(),two.load(),fail_.load());return fail_>0;}
