// blemma: small slots s=0,1,2 of the first node against depth of the last; same engine as closure.cpp. spine words over {bare, one leaf}. P(w)[t] = bits d: a throat line with first spine node on slot t, last spine node at depth d.
// exact for n<=E (brute force); above that only what ring composition + turning inside out gives.  closure E N
#define LIB
#include "slots.cpp"
struct T:S{int y;vector<unsigned>P;int dep(int s){return s<l?l-1-s:s-l;}
 void rec(int L){while(L>0&&used[L])L--; if(pos[x]>=0&&pos[y]>=0&&(P[pos[x]]>>dep(pos[y])&1))return; if(L==0){P[pos[x]]|=1u<<dep(pos[y]);return;}
  for(int a=max(0,l-L);a<l&&a+L<n;a++){int b=a+L;int p=at[a],q=at[b];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int r=p>=0?p:q,s=p>=0?b:a;for(int w:ad[r])if(pos[w]<0){vector<int>un;if(place(w,s,un))rec(L-1);unplace(w,un);}}
   else for(int u=0;u<n;u++)if(col[u]==0&&pos[u]<0)for(int w:ad[u])if(pos[w]<0){vector<int>un,u2;if(place(u,a,un)){if(place(w,b,u2))rec(L-1);unplace(w,u2);}unplace(u,un);}}}
 void go(int l_){l=l_;at.assign(n,-1);pos.assign(n,-1);used.assign(n+1,0);P.assign(l,0);rec(n-1);}};
struct W{unsigned b;int k;}; // bit i = leaf on spine node i
struct R{int l,cy;unsigned char same;array<unsigned,20>P;};
typedef unsigned long long U;static U key(unsigned b,int k){return (U)k<<32|b;}
int main(int c,char**v){int E=atoi(v[1]),N=atoi(v[2]);vector<vector<W>>by(N+1);
 for(int k=1;k<=N;k++)for(unsigned b=0;b<(1u<<k);b++){int n=k+__builtin_popcount(b);if(n<=N)by[n].push_back({b,k});if(k>=24&&0)break;}
 unordered_map<U,R>M;
 for(int n=1;n<=N;n++){auto&V=by[n];vector<R>res(V.size());
  #pragma omp parallel for schedule(dynamic,16)
  for(size_t i=0;i<V.size();i++){auto[b,k]=V[i];int L=0;for(int j=0;j<k;j++){if(j%2==0)L++;else if(b>>j&1)L++;}int H=n-L;R r;r.l=L;r.same=k%2;r.cy=k%2?L:H;r.P.fill(0);
   if(n<=E){vector<string>w;for(int j=0;j<k;j++)w.push_back(b>>j&1?"(())":"()");T t;(S&)t=build(w);int y=0;for(int j=0;j+1<k;j++)y+=1+(b>>j&1);t.y=y;if(n>1){t.go(L);for(int a=0;a<L;a++)r.P[a]=t.P[a];}
     if(n==1)r.P[0]=1;}
   else{for(int j=1;j<k;j++){auto&A=M.at(key(b&((1u<<j)-1),j));auto&B=M.at(key(b>>j,k-j));for(int a=0;a<A.l;a++)for(unsigned m=A.P[a];m;m&=m-1){int e=__builtin_ctz(m);if(e<B.l)r.P[a]|=B.P[e];}}
    auto q=r.P;for(int a=0;a<L;a++)for(unsigned m=q[a];m;m&=m-1)r.P[L-1-a]|=1u<<(r.cy-1-__builtin_ctz(m));}
   res[i]=r;}


  // claims on even words (y other colour), after stripping leading pairs of bare nodes: s=0: every d in 0..max(0,drift);  s=1: every d in lo..drift+1 (+2 if the last letter is 1), parity aside
  long tot=0,m0=0,m1=0;vector<string>e0,e1;
  for(size_t i=0;i<V.size();i++){auto[b,k]=V[i];M[key(b,k)]=res[i];}
  for(size_t i=0;i<V.size();i++){auto[b,k]=V[i];auto&r=res[i];if(k%2)continue;int L=r.l,H=n-L,dr=H-L;string s;for(int j=0;j<k;j++)s+=b>>j&1?'1':'0';bool z00=s.substr(0,2)=="00";if(!z00)tot++;
    int ev=0;for(int j=0;j<k;j++){int d=(j==0||j==k-1?1:2)+(b>>j&1);if(d%2==0&&j&&j<k-1)ev++;} // interior even nodes
    string miss;for(int d=0;d<=dr;d++)if(!(r.P[0]>>d&1))miss+=" "+to_string(d);if(miss.size()&&!z00){m0++;e0.push_back(s+" drift "+to_string(dr)+" miss"+miss);}
    if(L>1){string o;for(int d=0;d<r.cy;d++)o+=r.P[1]>>d&1?'#':'.';int top=dr+1+(s.back()=='1');string ms;for(int d=1;d<=top&&d<r.cy;d++)if(!(r.P[1]>>d&1))ms+=" "+to_string(d);bool par=k>2&&s.substr(1,k-2)==string(k-2,'1');if(ms.size()&&!par){m1++;e1.push_back(s+" drift "+to_string(dr)+" top "+to_string(top)+" miss"+ms+" row1 "+o);
       static map<string,long>H;H[ms]++;if(i==V.size()-1||1){} }}}
  printf("n %d even words not starting 00: %ld;  s=0 miss %ld;  s=1 some depth in 1..drift+1(+1 if last letter 1) missing: %ld\n",n,tot,m0,m1);for(size_t i=0;i<e0.size()&&i<1000;i++)printf("    0: %s\n",e0[i*e0.size()/min<size_t>(1000,e0.size())].c_str());for(size_t i=0;i<e1.size()&&i<1000;i++)printf("    1: %s\n",e1[i*e1.size()/min<size_t>(1000,e1.size())].c_str());
 }}
