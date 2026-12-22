// oneline: exact search for ONE throat line of a word (0/1.. digits = leaves) with x on slot s and the last spine node at depth d.  stdin: word s d -> YES slots / NO
#define LIB
#include "slots.cpp"
struct T:S{int y,sx,dy;bool done;vector<int>ans;long long c2=0;int dep(int s){return s<l?l-1-s:s-l;}
 bool pl(int u,int s,vector<int>&un){if(u==x&&s!=sx)return false;if(u==y&&dep(s)!=dy)return false;if(s==sx&&u!=x)return false;if(u!=y){int sy=col[y]?l+dy:l-1-dy;if(s==sy)return false;}return true;}
 void rec(int L){if(done)return;c2++;while(L>0&&used[L])L--;if(L==0){done=true;ans=pos;return;}
  for(int a=max(0,l-L);a<l&&a+L<n;a++){int b=a+L;int p=at[a],q=at[b];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int r=p>=0?p:q,s=p>=0?b:a;bool lf=false;for(int w:ad[r])if(pos[w]<0){if(ad[w].size()==1&&w!=x&&w!=y){if(lf)continue;lf=true;}vector<int>un;if(!pl(w,s,un))continue;if(place(w,s,un))rec(L-1);unplace(w,un);if(done)return;}}
   else for(int u=0;u<n;u++)if(col[u]==0&&pos[u]<0)for(int w:ad[u])if(pos[w]<0){vector<int>un,u2;if(!pl(u,a,un)||!pl(w,b,un))continue;if(place(u,a,un)){if(place(w,b,u2))rec(L-1);unplace(w,u2);}unplace(u,un);if(done)return;}}}};
int main(){string b;int s,d;while(cin>>b>>s>>d){vector<string>w;for(char c:b){string z="(";for(int k=0;k<c-'0';k++)z+="()";w.push_back(z+")");}T t;(S&)t=build(w);int y=0;for(size_t j=0;j+1<b.size();j++)y+=1+b[j]-'0';t.y=y;t.sx=s;t.dy=d;t.done=false;int L=0;for(int c:t.col)L+=c==0;t.l=L;t.at.assign(t.n,-1);t.pos.assign(t.n,-1);t.used.assign(t.n+1,0);t.rec(t.n-1);
 printf("%s %d %d %s",b.c_str(),s,d,t.done?"YES":"NO");if(t.done)for(int p:t.ans)printf(" %d",p);printf(" (%lld)\n",t.c2);fflush(stdout);}}
