// the class formula against the full rule: random words with a middle of each class, middle replaced freely by one of the same class
#include "dfs.h"
int main(int c,char**v){mt19937 r(atoi(v[1]));int T=atoi(v[2]);u64 ex=0,bd=0,df=0,dc=0,ndf=0,other=0;
 for(int it=0;it<T;it++){u8 f[3],l[3];do{for(int i=0;i<3;i++){f[i]=r()%4;l[i]=r()%4;}if(r()%2){int m=r()%2;for(int i=1+r()%2;i<3;i++){f[i]=m?1+2*(r()%2):2*(r()%2);l[i]=m?1+2*(r()%2):2*(r()%2);}}}while((!f[0]&&!f[1]&&!f[2])||(!l[0]&&!l[1]&&!l[2]));
  int kind=r()%2;auto mk=[&](int par,int s,int t4,int big){W m;if(kind==0){int n=1+2*(r()%big)+(par^1);for(int i=0;i<n;i++)m.push_back(1+2*(r()%2));}else{int n=t4+4*(r()%big);if(n==0)n=4;for(int i=0;i<n;i++)m.push_back(i%2?2-s:s);}return m;};
  int par=r()%2,s=2*(r()%2),t4=r()%4;W m1=mk(par,s,t4,5),m2=mk(par,s,t4,5);auto full=[&](W&m){W w(f,f+3);w.insert(w.end(),m.begin(),m.end());for(int i=2;i>=0;i--)w.push_back(l[i]);return w;};
  W w1=full(m1),w2=full(m2);bool bad=0;for(auto*w:{&w1,&w2})for(size_t i=0;i+2<w->size();i++)if(!(*w)[i]&&!(*w)[i+1]&&!(*w)[i+2])bad=1;if(bad)continue;
  bool e[2];int p=r()%6,q0=r()%12,qk=r()%3;bool ef=0;bool skip=0;
  for(int k=0;k<2;k++){W&w=k?w2:w1;G g;auto fl=g.strand(w,0);int ls=g.side[fl.second];int q=qk==0?g.cnt[ls]-1:qk==1?q0:q0%2+2*(6+r()%3);if(p>=g.cnt[0]||q>=g.cnt[ls]||(qk&&q==g.cnt[ls]-1)||(!ls&&p==q)||(p==0&&q<=4)||p==g.cnt[0]-1){skip=1;break;}bool bn;
   e[k]=exclG(w,p,q,&bn);bd+=bn;ex+=e[k];Inner in{kind,0};if(kind)in.us=(w[3]==2)?0:1;ef=exclF(f,l,ls,in,g.cnt[0]&3,g.cnt[1]&3,p,q,qk==0);if(ef!=e[k]){if(df++<5)printf("DIFF %s %d %d top%d G%d F%d\n",W2S(w).c_str(),p,q,qk==0,e[k],ef);}}
  if(skip)continue;ndf++;if(e[0]!=e[1]){if(dc++<5)printf("CLASS %s %s %d\n",W2S(w1).c_str(),W2S(w2).c_str(),p);}}
 // words whose inner letters (at least 3) are of neither kind must not be bound
 for(int it=0;it<T;it++){W w;int n=9+r()%10;bool b=0;for(int i=0;i<n;i++)w.push_back(r()%3?((i%2)*2):(r()%4));for(int i=0;i+2<n;i++)if(!w[i]&&!w[i+1]&&!w[i+2])b=1;if(b)continue;bool O=1,E=1;for(int i=3;i<n-3;i++){if(w[i]%2==0)O=0;if(w[i]%2||(i>3&&w[i]==w[i-1]))E=0;}if(O||E)continue;G g;auto fl=g.strand(w,0);int p=r()%5,q=r()%2?r()%g.cnt[g.side[fl.second]]:g.cnt[g.side[fl.second]]-1;bool bn;exclG(w,p,q,&bn);other++;if(bn){printf("BOUND outside the classes %s\n",W2S(w).c_str());}}
 printf("pairs of words %lu, bound %lu, excluded %lu, formula wrong %lu, class wrong %lu; words of no class %lu\n",ndf,bd,ex,df,dc,other);}
