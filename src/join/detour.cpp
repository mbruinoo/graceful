// detour.cpp < trees T with the leaf y marked [] : goes through every graceful line of T with v on slot 0 and counts those in which
//  y alone | y and another leaf a together (neither alone), a named by its parent | y and its parent p together (p-y is the end of a leg)   come off, slots closed, leaving a graceful line,
//  and those in which some a comes off alone and then y does.   Leaves alike are counted once.
#include <bits/stdc++.h>
using namespace std; int m,Y;vector<int>par,pos,prevtwin;vector<vector<int>>K;vector<char>us,ul;long cnt,al,pr,leg,sq;map<int,long> who;
bool off(vector<int> R){int n=m;vector<char>u(m,0);sort(R.begin(),R.end());for(int i=1;i<m;i++){bool r=false;for(int x:R)r|=x==i;if(r)continue;int a=pos[i],b=pos[par[i]],c=0;if(a>b)swap(a,b);for(int x:R)c+=a<pos[x]&&pos[x]<b;int l=b-a-c;if(l<=0||u[l]||l>=m-(int)R.size())return false;u[l]=1;}return true;}
void line(){cnt++;bool A=off({Y});al+=A;bool p2=false,s2=false;for(int a=1;a<m;a++)if(a!=Y&&K[a].empty()){bool o=off({a}),t=off({a,Y});if(t&&!o&&!A){p2=true;who[par[a]]++;}if(t&&o)s2=true;}pr+=p2;sq+=s2;if(par[Y]&&K[par[Y]].size()==1)leg+=off({par[Y],Y});}
void rec(int i){if(i==m){line();return;}int q=pos[par[i]];int hi=prevtwin[i]?pos[prevtwin[i]]-1:m-1;for(int s=1;s<=hi;s++)if(!us[s]&&!ul[abs(s-q)]){us[s]=ul[abs(s-q)]=1;pos[i]=s;rec(i+1);us[s]=ul[abs(s-q)]=0;}}
int main(){string s;while(cin>>s){par.clear();K.clear();Y=0;vector<int>st;for(char c:s)if(c=='('||c=='['){if(c=='[')Y=par.size();par.push_back(st.empty()?-1:st.back());K.push_back({});if(!st.empty())K[st.back()].push_back(par.size()-1);st.push_back(par.size()-1);}else st.pop_back();m=par.size();
  pos.assign(m,0);us.assign(m,0);ul.assign(m,0);us[0]=1;prevtwin.assign(m,0);for(int u=0;u<m;u++){int l=0;for(int w:K[u])if(K[w].empty()&&w!=Y){prevtwin[w]=l;l=w;}}cnt=al=pr=leg=sq=0;who.clear();rec(1);
  printf("%s nodes %d lines %ld  y alone %ld  y with another leaf %ld  y with p %ld  a leaf, then y %ld  | partner on node:",s.c_str(),m,cnt,al,pr,leg,sq);for(auto&e:who)printf(" %d(deg %d):%ld",e.first,(int)K[e.first].size()+1,e.second);puts("");fflush(stdout);}}
