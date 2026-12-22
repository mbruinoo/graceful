// ringlines: one throat line for every half-comb word of <=E nodes and every pair (slot of x, depth of the last spine node) that occurs.
// output: word slot depth | slot of each node (spine node, then its leaves, along the spine).    usage: ringlines q E
#define LIB
#include "slots.cpp"
struct T:S{int y,sm;vector<unsigned>P;string w;int dep(int s){return s<l?l-1-s:s-l;}
 void rec(int L){while(L>0&&used[L])L--; if(pos[x]>=0&&(pos[x]>=sm))return; if(pos[x]>=0&&pos[y]>=0&&(P[pos[x]]>>dep(pos[y])&1))return; if(L==0){P[pos[x]]|=1u<<dep(pos[y]);printf("%s %d %d |",w.c_str(),pos[x],dep(pos[y]));for(int u=0;u<n;u++)printf(" %d",pos[u]);puts("");return;}
  for(int a=max(0,l-L);a<l&&a+L<n;a++){int b=a+L;int p=at[a],q=at[b];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int r=p>=0?p:q,s=p>=0?b:a;int leafdone=0;for(int w:ad[r])if(pos[w]<0){if(ad[w].size()==1&&w!=y&&w!=x){if(leafdone)continue;leafdone=1;}vector<int>un;if(place(w,s,un))rec(L-1);unplace(w,un);}}
   else for(int u=0;u<n;u++)if(col[u]==0&&pos[u]<0)for(int w:ad[u])if(pos[w]<0){vector<int>un,u2;if(place(u,a,un)){if(place(w,b,u2))rec(L-1);unplace(w,u2);}unplace(u,un);}}}
 void go(int l_,int sm_){l=l_;sm=sm_;at.assign(n,-1);pos.assign(n,-1);used.assign(n+1,0);P.assign(l,0);rec(n-1);}};
map<string,array<unsigned char,8>> tab; // word -> for slot s: set of depths <=7
int main(int c,char**v){int q=atoi(v[1]),E=atoi(v[2]);puts("0 0 0 | 0");
 set<string>all;function<void(string,int)>go=[&](string w,int f){int n=0;for(char c:w)n+=1+c-'0';if(n>E)return;if(n>1)all.insert(w);int isF=(w.size()+f)%2;for(int a=0;a<=(isF?q:0);a++)go(w+char('0'+a),f);};go("",0);go("",1);
 for(auto&w:all){vector<string>v;for(char c:w){string b="(";for(int k=0;k<c-'0';k++)b+="()";v.push_back(b+")");}T t;(S&)t=build(v);int y=0;for(size_t j=0;j+1<w.size();j++)y+=1+w[j]-'0';t.y=y;t.w=w;int L=0;for(int c:t.col)L+=c==0;t.go(L,99);}}
