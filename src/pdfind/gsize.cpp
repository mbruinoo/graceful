// gsize.cpp: least group size.  ./gsize [CAP] < TREES (nested brackets, v outermost).  Goes through every graceful line with v on slot 0.
// A set of leaves is clean if taking it off leaves a graceful line.  For a line: every leaf class (leaves alike under symmetries fixing v) needs one
// leaf in a clean set; the line's size is the largest set needed.  gB: any clean set containing the leaf.  gA: only leaves on the same node as the leaf.
// Prints TREE nodes top(1 if v has largest degree) gA gB lines;  0 = no line with sets of at most CAP leaves (default 4).
#include <bits/stdc++.h>
using namespace std;
int m,par[32],lab[32],cls[32],ncl,CAP=4,bestA,bestB;long nl;vector<int> kid[32],leaves,sib[32];vector<vector<int>> cl;bool usedL[32],usedD[32];
bool clean(const int*S,int k){int rm[32]={0};for(int i=0;i<k;i++)rm[lab[S[i]]]=1;int below[32],c=0;for(int p=0;p<m;p++){below[p]=c;c+=rm[p];}
    unsigned seen=0;for(int u=1;u<m;u++){if(rm[lab[u]])continue;int d=abs((lab[u]-below[lab[u]])-(lab[par[u]]-below[lab[par[u]]]));if(seen>>d&1)return 0;seen|=1u<<d;}return 1;}
// least clean set containing y, taken from pool, of size at most cap (cap+1 if none)
int least(int y,const vector<int>&pool,int cap){int S[8];S[0]=y;if(cap<1)return cap+1;if(clean(S,1))return 1;int n=pool.size();
    for(int k=2;k<=cap;k++){vector<int> ix(k-1);iota(ix.begin(),ix.end(),0);if(n-1<k-1)break;vector<int> o;for(int z:pool)if(z!=y)o.push_back(z);
        while(1){for(int i=0;i<k-1;i++)S[i+1]=o[ix[i]];if(clean(S,k))return k;int i=k-2;while(i>=0&&ix[i]==(int)o.size()-(k-1)+i)i--;if(i<0)break;ix[i]++;for(int j=i+1;j<k-1;j++)ix[j]=ix[j-1]+1;}}
    return cap+1;}
void line(){nl++;
    if(bestB>1){int cap=bestB-1,g=0;for(auto&c:cl){int b=cap+1;for(int y:c){b=min(b,least(y,leaves,cap));if(b==1)break;}g=max(g,b);if(g>cap)break;}if(g<=cap)bestB=g;}
    if(bestA>1){int cap=bestA-1,g=0;for(auto&c:cl){int b=cap+1;for(int y:c){b=min(b,least(y,sib[par[y]],cap));if(b==1)break;}g=max(g,b);if(g>cap)break;}if(g<=cap)bestA=g;}}
void rec(int u){if(bestA==1&&bestB==1)return;if(u==m){line();return;}int p=lab[par[u]];
    for(int x=1;x<m;x++){if(usedL[x])continue;int d=abs(x-p);if(usedD[d])continue;usedL[x]=usedD[d]=1;lab[u]=x;rec(u+1);usedL[x]=usedD[d]=0;if(bestA==1&&bestB==1)return;}}
int main(int c,char**v){if(c>1)CAP=atoi(v[1]);string s;
    while(cin>>s){m=0;vector<int> st;for(int i=0;i<32;i++){kid[i].clear();sib[i].clear();}
        for(char ch:s){if(ch=='('){int u=m++;par[u]=st.empty()?-1:st.back();if(u)kid[par[u]].push_back(u);st.push_back(u);}else st.pop_back();}   // preorder: parents first
        vector<string> can(m);for(int u=m-1;u>=0;u--){vector<string> k;for(int w:kid[u])k.push_back(can[w]);sort(k.begin(),k.end());can[u]="(";for(auto&t:k)can[u]+=t;can[u]+=")";}
        map<pair<int,string>,int> id;cls[0]=0;for(int u=1;u<m;u++){auto key=make_pair(cls[par[u]],can[u]);if(!id.count(key)){int n=id.size()+1;id[key]=n;}cls[u]=id[key];}
        leaves.clear();cl.clear();map<int,vector<int>> byc;for(int u=1;u<m;u++)if(kid[u].empty()){leaves.push_back(u);sib[par[u]].push_back(u);byc[cls[u]].push_back(u);}
        for(auto&e:byc)cl.push_back(e.second);
        int dmax=0;for(int u=0;u<m;u++)dmax=max<int>(dmax,kid[u].size()+(u>0));
        memset(usedL,0,sizeof usedL);memset(usedD,0,sizeof usedD);lab[0]=0;usedL[0]=1;bestA=bestB=CAP+1;nl=0;rec(1);
        printf("%s %d %d %d %d %ld\n",s.c_str(),m,(int)kid[0].size()==dmax,bestA>CAP?0:bestA,bestB>CAP?0:bestB,nl);fflush(stdout);}}
