// Does one cut give the corner-sum demands (first on p, last on q, p+q >= mu and depth sum >= mu) from smaller ones? No: see INNER2.md section 5. corner_cut TABLES show < words
// every place of every spine node from three pieces X|M|Y, v = last step of X (or mirrored); M by A'' (or A' with MODE=1), X,Y by N; pieces <=25 nodes by table
#include "tab.h"
static Tables T; static int MODE=0; static vector<vector<uint32_t>> endset; 
static int muf(int n){return n<=27?4:8*n/25-3;}
struct Wd{ string s; int L; vector<array<int,2>> pre; vector<int> z; // z: prefix count of zeros
 Wd(string a):s(a),L(a.size()),pre(L+1),z(L+1){pre[0]={0,0};z[0]=0;for(int i=0;i<L;i++){pre[i+1]=pre[i];pre[i+1][i&1]++;if(s[i]=='1')pre[i+1][!(i&1)]++;z[i+1]=z[i]+(s[i]=='0');}}
 int c(int i,int j,int side)const{return pre[j][side]-pre[i][side];} int n(int i,int j)const{return c(i,j,0)+c(i,j,1);}
 W sub(int i,int j)const{W w{j-i,0};for(int k=i;k<j;k++)if(s[k]=='1')w.b|=1ull<<(k-i);return w;}
 // excluded demand on stretch [i,j): first on p, last on q (own side coordinates)
 bool ex(int i,int j,int p,int q)const{int L=j-i;int A=c(i,j,0),B=c(i,j,1);int F=c(i,j,i&1),G=c(i,j,(j-1)&1);int D=(A-1)*(B-1);if(s[i]=='1')D+=p;if(s[j-1]=='1')D+=q; int zi=z[j-1]-z[i+1]; if(zi>2)return false; // inner zeros
  for(int k=i+1;k<j-1;k++)if(s[k]=='0'){bool kn=false;int last=c(i,j,k&1)-1;if(k==i+1&&s[i]=='0'&&(p==0||p==F-1)){kn=true;D+=p?last:0;}else if(k==j-2&&s[j-1]=='0'&&(q==0||q==G-1)){kn=true;D+=q?last:0;}if(!kn)return false;}return D&1;}
};
// can the end step (at == last: j-1, else i) of stretch stand on place a, rest free
static bool endok(const Wd&w,int i,int j,bool last,int a){int side=(last?j-1:i)&1;int G=w.c(i,j,side);if(a<0||a>=G)return false;if(w.n(i,j)<=T.N){W x=w.sub(i,j);if(last)x=x.rev();return T.row(x)[a]!=0;}
 bool zed= last? w.s[i]=='0'&&w.z[j]-w.z[i]==1 : w.s[j-1]=='0'&&w.z[j]-w.z[i]==1; return !(zed&&a%2);}
static bool mid(const Wd&w,int i,int j,int p,int q){int F=w.c(i,j,i&1),G=w.c(i,j,(j-1)&1);if(p<0||p>=F||q<0||q>=G)return false;int n=w.n(i,j);if(n<=T.N)return T.row(w.sub(i,j))[p]>>q&1; if(((j-i)&1)&&p==q)return false; int m=muf(n);
 if(MODE==0){if(p+q<m||F+G-2-p-q<m)return false;} else { bool ok=(p<2&&q>=m)||(q<2&&p>=m)||(F-1-p<2&&G-1-q>=m)||(G-1-q<2&&F-1-p>=m); if(!ok)return false;} return !w.ex(i,j,p,q);}

static bool cutit(const Wd&w,int p,int q){int L=w.L,f=0,g=(L-1)&1;for(int c=1;c<L;c++){int zs=(c-1)&1,us=c&1;int P=w.c(0,c,zs),Q=w.c(c,L,us),Fx=w.c(0,c,0),Gx=w.c(0,c,g),Fy=w.c(c,L,0),Gy=w.c(c,L,g);
  auto pc=[&](int i,int j,int a,int b){ if(j-i==1){return a==0&&b==0;} return mid(w,i,j,a,b);};
  if(p<Fx&&q>=Gx)for(int d=0;d<P&&d<Q;d++)if(pc(0,c,p,P-1-d)&&pc(c,L,d,q-Gx))return true;
  if(p>=Fy&&q<Gy)for(int d=0;d<P&&d<Q;d++)if(pc(0,c,p-Fy,d)&&pc(c,L,Q-1-d,q))return true;}(void)f;return false;}
int main(int c,char**v){T.load(v[1]);int show=atoi(v[2]);vector<string> ws;string s;while(cin>>s)ws.push_back(s);long tot=0,mis=0;int pr=0;map<int,long> by;
#pragma omp parallel for schedule(dynamic,1) reduction(+:tot,mis)
 for(size_t i=0;i<ws.size();i++){Wd w(ws[i]);int L=w.L,n=w.n(0,L),m=muf(n),F=w.c(0,L,0),G=w.c(0,L,(L-1)&1);int one=0;for(int p=0;p<F;p++)for(int q=0;q<G;q++){if(p+q<m||p+q>F+G-2-p-q)continue;if((L&1)&&p==q)continue;if(w.ex(0,L,p,q))continue;tot++;if(!cutit(w,p,q)){mis++;
#pragma omp critical
  {by[p+q-m]++;if(one++<2&&pr++<show)printf("  %s p%d q%d F%d G%d mu%d\n",ws[i].c_str(),p,q,F,G,m);}}}}
 printf("words %zu demands %ld no cut %ld; by p+q-mu:",ws.size(),tot,mis);int k=0;for(auto&x:by)if(k++<12)printf(" %d:%ld",x.first,x.second);puts("");}
