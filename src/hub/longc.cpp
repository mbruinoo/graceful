// longc: spine words over {bare, one leaf}. P(w)[t] = bits d: a throat line with first spine node on slot t, last spine node at depth d.
// one long word at a time: all its factors by composition + turning inside out, from exact pieces of n<=E.  longc E < words (0/1 strings), "p" shows the matrix
#define LIB
#include "slots.cpp"
struct T:S{int y;vector<unsigned>P;int dep(int s){return s<l?l-1-s:s-l;}
 void rec(int L){while(L>0&&used[L])L--; if(pos[x]>=0&&pos[y]>=0&&(P[pos[x]]>>dep(pos[y])&1))return; if(L==0){P[pos[x]]|=1u<<dep(pos[y]);return;}
  for(int a=max(0,l-L);a<l&&a+L<n;a++){int b=a+L;int p=at[a],q=at[b];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int r=p>=0?p:q,s=p>=0?b:a;for(int w:ad[r])if(pos[w]<0){vector<int>un;if(place(w,s,un))rec(L-1);unplace(w,un);}}
   else for(int u=0;u<n;u++)if(col[u]==0&&pos[u]<0)for(int w:ad[u])if(pos[w]<0){vector<int>un,u2;if(place(u,a,un)){if(place(w,b,u2))rec(L-1);unplace(w,u2);}unplace(u,un);}}}
 void go(int l_){l=l_;at.assign(n,-1);pos.assign(n,-1);used.assign(n+1,0);P.assign(l,0);rec(n-1);}};

typedef bitset<192> BS; struct Q{int l,cy,n;vector<BS>P;};
static map<string,Q> memo;
Q exactQ(const string&b){auto it=memo.find(b);if(it!=memo.end())return it->second;int k=b.size();vector<string>w;for(char ch:b)w.push_back(ch=='1'?"(())":"()");T t;(S&)t=build(w);int L=0;for(int q:t.col)L+=q==0;Q r;r.n=t.n;r.l=L;r.cy=k%2?L:t.n-L;r.P.assign(L,BS());
 if(t.n==1)r.P[0][0]=1;else{int y=0;for(int j=0;j+1<k;j++)y+=1+(b[j]=='1');t.y=y;t.go(L);for(int a=0;a<L;a++)for(int d=0;d<32;d++)if(t.P[a]>>d&1)r.P[a][d]=1;}
 return memo[b]=r;}
int main(int c,char**v){int E=atoi(v[1]);bool show=c>2;string b;while(cin>>b){int k=b.size();vector<vector<Q>>M(k,vector<Q>(k+1));
 for(int len=1;len<=k;len++)for(int i=0;i+len<=k;i++){string f=b.substr(i,len);int n=len+count(f.begin(),f.end(),'1');if(n<=E){M[i][len]=exactQ(f);continue;}
  Q r;r.n=n;int L=0;for(int j=0;j<len;j++)L+=j%2==0||f[j]=='1';r.l=L;r.cy=len%2?L:n-L;r.P.assign(L,BS());
  for(int j=1;j<len;j++){auto&A=M[i][j];auto&B=M[i+j][len-j];int m=min(A.cy,B.l);for(int a=0;a<A.l;a++)for(int e=A.P[a]._Find_first();e<m;e=A.P[a]._Find_next(e))r.P[a]|=B.P[e];}
  auto q=r.P;for(int a=0;a<L;a++)for(int e=q[a]._Find_first();e<192;e=q[a]._Find_next(e))r.P[L-1-a][r.cy-1-e]=1;
  M[i][len]=r;}
 auto&r=M[0][k];printf("%.60s n=%d L=%d H=%d miss:",b.c_str(),r.n,r.l,r.n-r.l);for(int a=0;a<r.l;a++)if(r.P[a].none())printf(" %d",a);
 long fac=0,bad=0,mid=0;for(int len=1;len<=k;len++)for(int i=0;i+len<=k;i++){auto&r=M[i][len];if(r.n<14)continue;fac++;for(int a=0;a<r.l;a++)if(r.P[a].none()){if(2*a==r.l-1)mid++;else bad++;}}
 printf(" | factors n>=14: %ld, middle slot missed %ld, other slots missed %ld\n",fac,mid,bad);
 if(show)for(int a=0;a<r.l;a++){printf("%3d ",a);for(int d=0;d<r.cy;d++)putchar(r.P[a][d]?'#':'.');puts("");}}}
