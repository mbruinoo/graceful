// Theorem 4's table on real labellings: every word of 19..N nodes. Usage: places N [job jobs]
// Places of the last spine node reached by joining (Kotzig) short last pieces, labelled by complete search, to
// beginnings; what stays open goes to a direct search. Promised by the table and not found -> OPEN.
// Found and not promised -> CONTRADICTION. A sample is rebuilt as a whole labelling and tested from the definition.
#include "lab.h"
#include <cstring>
#include <algorithm>
typedef unsigned u32;
struct Bm{int A;vector<u32> r;};
static unordered_map<string,Bm> bm;
static const int YM=18;
static void allwords(int n,string&w,int left,int z,const function<void(const string&)>&f){if(!left){f(w);return;}for(int c=0;c<3;c++){if((c==0&&z==2)||c+1>left)continue;w.push_back('0'+c);allwords(n,w,left-c-1,c?0:z+1,f);w.pop_back();}}
static bool isAlt(const string&m){for(size_t i=0;i<m.size();i++)if(m[i]!=(i%2?'0':'2'))return false;return !m.empty()&&m.back()=='2';}
static int row(const string&w){int L=w.size();if(w[0]=='0'){bool ok=true;for(int i=1;i<L;i++)if(w[i]!='1')ok=false;if(ok)return 1;}
 string r;if(w[0]=='1')r=w.substr(1);else if(w[0]=='0'&&w[1]=='0')r=w.substr(2);else return 0;
 if(isAlt(r))return 2;const char*e[]={"0","1","00","10","100"};int id[]={3,4,4,5,6};
 for(int i=0;i<5;i++){int m=strlen(e[i]);if((int)r.size()>m&&r.substr(r.size()-m)==e[i]&&isAlt(r.substr(0,r.size()-m)))return id[i];}return 0;}
static bool promised(int r,int n,int q,int G){int m=n%8;bool ext=q==0||q==G-1;switch(r){case 0:return true;case 1:return q%2==0;case 2:return (m==1)==(q%2==0);case 3:return (m==2)==(q%2==0);case 4:return m==3;case 5:return m==4||!ext;case 6:return m==5||!ext;}return false;}
struct St{u32 V[40];int c[40][2];int nn[40];};
ll words[40],met[40],srch[40],open_[40],contra[40],samp[40],bad[40],sexc[40];int N,job=0,jobs=1;static St S;
static u32 rev(u32 v,int G){u32 r=0;for(int i=0;i<G;i++)if(v>>i&1)r|=1u<<(G-1-i);return r;}
static void dfs(string&w,int n,int z){int l=w.size();
 if(l){int s=(l-1)&1,G=S.c[l][s];u32 V=0;if(n<=YM){for(u32 r:bm[w].r)V|=r;}
  else{for(int c=l-1;c>=1;c--){int yn=n-S.nn[c];if(yn>YM)break;const Bm&Y=bm[w.substr(c)];int sx=(c-1)&1,zz=S.c[c][sx],g=S.c[c][s];u32 X=S.V[c];for(int d=0;d<Y.A&&d<zz;d++)if(X>>(zz-1-d)&1)V|=Y.r[d]<<g;}V|=rev(V,G);}
  if(n>YM&&n<19){Tree t=wtree(w);for(int q=0;q<G;q++)if(!(V>>q&1)){vector<int>o;if(find_lab(t,{{t.sp[l-1],q}},o,2,4000)&&alphaplaces(t,o))V|=1u<<q;}}
  if(n>=19){words[n]++;int r=row(w);for(int q=0;q<G;q++){bool pr=promised(r,n,q,G),h=V>>q&1;if(!h&&pr){Tree t=wtree(w);vector<int>o;srch[n]++;if(find_lab(t,{{t.sp[l-1],q}},o)&&alphaplaces(t,o)&&o[t.sp[l-1]]==q){h=true;V|=1u<<q;}else{open_[n]++;printf("OPEN %s q=%d\n",w.c_str(),q);}}
    if(h&&!pr){contra[n]++;printf("CONTRADICTION %s q=%d\n",w.c_str(),q);}if(h)met[n]++;}
   if(r||rng()%(n<24?300:20000)==0){Word W(w);Tree t=wtree(w);for(int q=0;q<G;q++){vector<int>o;bool f=false;for(int p=0;p<t.sz[0]&&!f;p++)if(W.M[0][l-1][p][q]){W.trace(0,l-1,p,q,o);f=true;}if(!f&&!(promised(r,n,q,G)&&find_lab(t,{{t.sp[l-1],q}},o)))continue;samp[n]++;if(!alphaplaces(t,o)||o[t.sp[l-1]]!=q)bad[n]++;}}}
  S.V[l]=V;}
 for(int c=0;c<3;c++){if((c==0&&z==2)||n+c+1>N)continue;if(l==5){string x=w+(char)('0'+c);if((int)(hash<string>()(x)%jobs)!=job)continue;}
  int s=l&1;S.c[l+1][s]=S.c[l][s]+(c==2?2:1);S.c[l+1][s^1]=S.c[l][s^1]+(c?1:0);S.nn[l+1]=n+c+1;w.push_back('0'+c);dfs(w,n+c+1,c?0:z+1);w.pop_back();}}
int main(int a,char**v){N=atoi(v[1]);if(a>3){job=atoi(v[2]);jobs=atoi(v[3]);}
 BMAX=13;for(int n=1;n<=YM;n++){string w;allwords(n,w,n,0,[&](const string&x){Word W(x);Bm b;b.A=W.cnt(0,W.L-1,0);for(auto&r:W.M[0][W.L-1])b.r.push_back((u32)r.to_ulong());bm[x]=b;});}
 fprintf(stderr,"base done %zu\n",bm.size());string w;dfs(w,0,0);
 for(int n=19;n<=N;n++)printf("n=%d words %lld places met %lld by-search %lld OPEN %lld CONTRADICTION %lld whole labellings tested %lld bad %lld\n",n,words[n],met[n],srch[n],open_[n],contra[n],samp[n],bad[n]);}
