// chips: spine words over {bare, one leaf}. P(w)[t] = bits d: a throat line with first spine node on slot t, last spine node at depth d.
// one long word at a time: all its factors by composition + turning inside out, from exact pieces of n<=E.  chips E < words (0/1 strings), "p" shows the matrix
#define LIB
#include "slots.cpp"
struct T:S{int y;vector<unsigned>P;int dep(int s){return s<l?l-1-s:s-l;}
 void rec(int L){while(L>0&&used[L])L--; if(pos[x]>=0&&pos[y]>=0&&(P[pos[x]]>>dep(pos[y])&1))return; if(L==0){P[pos[x]]|=1u<<dep(pos[y]);return;}
  for(int a=max(0,l-L);a<l&&a+L<n;a++){int b=a+L;int p=at[a],q=at[b];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int r=p>=0?p:q,s=p>=0?b:a;for(int w:ad[r])if(pos[w]<0){vector<int>un;if(place(w,s,un))rec(L-1);unplace(w,un);}}
   else for(int u=0;u<n;u++)if(col[u]==0&&pos[u]<0)for(int w:ad[u])if(pos[w]<0){vector<int>un,u2;if(place(u,a,un)){if(place(w,b,u2))rec(L-1);unplace(w,u2);}unplace(u,un);}}}
 void go(int l_){l=l_;at.assign(n,-1);pos.assign(n,-1);used.assign(n+1,0);P.assign(l,0);rec(n-1);}};

// Restricted: slots of x reached by  chip then suffix, and turning inside out.  A chip is an exact piece n<=E or a zigzag (caterpillar) of any size, or zigzag+exact piece turned inside out (Z=1).
typedef bitset<192> BS; struct Q{int l,cy,n;vector<BS>P;};
static map<string,Q> memo;
Q exactQ(const string&b){auto it=memo.find(b);if(it!=memo.end())return it->second;int k=b.size();vector<string>w;for(char ch:b)w.push_back(ch=='1'?"(())":"()");T t;(S&)t=build(w);int L=0;for(int q:t.col)L+=q==0;Q r;r.n=t.n;r.l=L;r.cy=k%2?L:t.n-L;r.P.assign(L,BS());
 if(t.n==1)r.P[0][0]=1;else{int y=0;for(int j=0;j+1<k;j++)y+=1+(b[j]=='1');t.y=y;t.go(L);for(int a=0;a<L;a++)for(int d=0;d<32;d++)if(t.P[a]>>d&1)r.P[a][d]=1;}
 return memo[b]=r;}
int main(int c,char**v){int E=atoi(v[1]);int Z=c>2?atoi(v[2]):0;string b;while(cin>>b){int k=b.size();vector<BS>X(k+1);vector<int>Ls(k+1);long bad=0,mid=0;string msg;
 for(int i=k-1;i>=0;i--){int L=0,n=0;for(int j=i;j<k;j++){L+=(j-i)%2==0||b[j]=='1';n+=1+(b[j]=='1');}Ls[i]=L;
  auto add=[&](int len,int t,int e){if(i+len==k)X[i][t]=1;else if(e<192&&e>=0&&X[i+len][e])X[i][t]=1;};
  int l=0,h=0;vector<array<int,2>>pre={{0,0}};
  for(int len=1;i+len<=k;len++){int j=i+len-1;if((len-1)%2==0){l++;h+=b[j]=='1';}else{h++;l+=b[j]=='1';}pre.push_back({l,h});int cy=len%2?l:h;
   if(l+h<=E){auto Q=exactQ(b.substr(i,len));for(int t=0;t<l;t++)for(int e=Q.P[t]._Find_first();e<192;e=Q.P[t]._Find_next(e))add(len,t,e);}
   add(len,0,0);add(len,l-1,cy-1);
   if(Z)for(int q=1;q<len;q++){int l2=0,h2=0;for(int z=q;z<len;z++){((z-q)%2==0?l2:h2)++;if(b[i+z]=='1')((z-q)%2==0?h2:l2)++;}if(l2+h2>E)continue;auto Q=exactQ(b.substr(i+q,len-q));
     for(int e=Q.P[0]._Find_first();e<192;e=Q.P[0]._Find_next(e)){add(len,0,e);add(len,l-1,cy-1-e);}}}
  auto q=X[i];for(int t=0;t<L;t++)if(q[t])X[i][L-1-t]=1;
  if(n>=14)for(int t=0;t<L;t++)if(!X[i][t]){if(2*t==L-1)mid++;else{bad++;if(i==0)msg+=" "+to_string(t);}}}
 printf("%.60s L=%d: suffixes: middle missed %ld, other missed %ld; whole word misses%s\n",b.c_str(),Ls[0],mid,bad,msg.c_str());}}
