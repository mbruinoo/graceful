// gslot.cpp < "TREE MASK" lines : TREE rooted at b, MASK of wanted slots s; prints the wanted slots of b that occur in a graceful line of TREE (search by largest length; complete unless "?")
#include <bits/stdc++.h>
using namespace std; int m;vector<int>par;vector<vector<int>>A;vector<int>pos,at;long lim;
bool rec(int l){if(!l)return true;if(--lim<0)return false;for(int i=0;i+l<m;i++){int j=i+l,u=at[i],w=at[j];
  if(u>=0&&w>=0)continue;                       // both ends placed: that length would already be used by its edge, see below
  if(u<0&&w<0)continue;int s=u>=0?u:w,e=u>=0?j:i;for(int x:A[s])if(pos[x]<0){ // place x at e; all its placed neighbours only s (tree grown connected from b? not needed)
      pos[x]=e;at[e]=x;if(rec(l-1))return true;pos[x]=-1;at[e]=-1;}}
  return false;}
// lengths are not used in descending order by a connected growth in general, so do plain order: BFS placement with used lengths
vector<int> ord;vector<char>us,ul;vector<string>cd;bool bfs(size_t k){if(k==ord.size())return true;if(--lim<0)return false;int x=ord[k],q=pos[par[x]];int hi=m-1;if(k&&par[ord[k-1]]==par[x]&&cd[ord[k-1]]==cd[x])hi=pos[ord[k-1]]-1;
  for(int s=hi;s>=0;s--)if(!us[s]&&!ul[abs(s-q)]){us[s]=ul[abs(s-q)]=1;pos[x]=s;if(bfs(k+1))return true;us[s]=ul[abs(s-q)]=0;}return false;}
int main(){string t;unsigned M;while(cin>>t>>M){par.clear();vector<int>st;for(char c:t)if(c=='('){par.push_back(st.empty()?-1:st.back());st.push_back(par.size()-1);}else st.pop_back();m=par.size();cd.assign(m,"");{int i=-1;vector<int>s2;for(char c:t){if(c=='('){i++;s2.push_back(i);}for(int x:s2)cd[x]+=c;if(c==')')s2.pop_back();}}
  ord.clear();vector<int>q{0};for(size_t i=0;i<q.size();i++){vector<int>k;for(int x=1;x<m;x++)if(par[x]==q[i])k.push_back(x);sort(k.begin(),k.end(),[](int a,int b){return cd[a]<cd[b];});for(int x:k){q.push_back(x);ord.push_back(x);}}
  printf("%s %u",t.c_str(),M);bool open=false;for(int s=0;s<m;s++)if(M>>s&1){pos.assign(m,-1);us.assign(m,0);ul.assign(m,0);pos[0]=s;us[s]=1;lim=3000000;if(bfs(0))printf(" %d",s);else if(lim<0)open=true;}puts(open?" ?":"");fflush(stdout);}}
