// one1: exact search for ONE throat line of a word with x on slot s (end depth free).  stdin: word s -> YES slots of all nodes / NO
#define LIB
#include "slots.cpp"
struct T:S{int sx;bool done;vector<int>ans;
 bool pl(int u,int s){return (u==x)==(s==sx);}
 void rec(int L){if(done)return;while(L>0&&used[L])L--;if(L==0){done=true;ans=pos;return;}
  for(int a=max(0,l-L);a<l&&a+L<n;a++){int b=a+L;int p=at[a],q=at[b];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int r=p>=0?p:q,s=p>=0?b:a;bool lf=false;for(int w:ad[r])if(pos[w]<0){if(ad[w].size()==1&&w!=x){if(lf)continue;lf=true;}if(!pl(w,s))continue;vector<int>un;if(place(w,s,un))rec(L-1);unplace(w,un);if(done)return;}}
   else for(int u=0;u<n;u++)if(col[u]==0&&pos[u]<0)for(int w:ad[u])if(pos[w]<0){if(!pl(u,a)||!pl(w,b))continue;vector<int>un,u2;if(place(u,a,un)){if(place(w,b,u2))rec(L-1);unplace(w,u2);}unplace(u,un);if(done)return;}}}};
int main(){string b;int s;while(cin>>b>>s){vector<string>w;for(char c:b){string z="(";for(int k=0;k<c-'0';k++)z+="()";w.push_back(z+")");}T t;(S&)t=build(w);t.l=0;for(int k:t.col)t.l+=k==0;t.sx=s;t.done=false;t.at.assign(t.n,-1);t.pos.assign(t.n,-1);t.used.assign(t.n+1,0);t.rec(t.n-1);
 printf("%s %d %s",b.c_str(),s,t.done?"YES":"NO");if(t.done)for(int p:t.ans)printf(" %d",p);puts("");fflush(stdout);}}
