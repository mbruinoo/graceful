// agree.cpp: naive check of the pair tables, sharing no code with solve.h. Fills the tree node by node (parent first), complete.
// usage: agree TABLEPREFIX NMAX    compares every (p,q) of every word: wrong = in the table but no labelling, missing = labelling but not in the table
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
struct T{vector<int> par,sd;int A=0,B=0,last=0;vector<int> pl;vector<char> ua,ub,us;vector<vector<char>> hit;
 void add(int p){par.push_back(p);int s=p<0?0:1-sd[p];sd.push_back(s);(s?B:A)++;}
 void go(size_t i){if(i==par.size()){hit[pl[0]][pl[last]]=1;return;}auto&u=sd[i]?ub:ua;int m=sd[i]?B:A;for(int x=0;x<m;x++)if(!u[x]){int s=i?x+pl[par[i]]:0;if(i&&(s>(int)par.size()-2||us[s]))continue;u[x]=1;if(i)us[s]=1;pl[i]=x;go(i+1);u[x]=0;if(i)us[s]=0;}}};
int main(int c,char**v){long pairs=0,wrong=0,miss=0;int N=atoi(v[2]);for(int n=2;n<=N;n++){FILE*f=fopen((string(v[1])+to_string(n)).c_str(),"rb");unsigned long long w;int a;while(fread(&w,8,1,f)==1){if(fread(&a,4,1,f)!=1)return 1;vector<unsigned> r(a);if((int)fread(r.data(),4,a,f)!=a)return 1;string s;while(w>1){s+=char('0'+(w&3));w>>=2;}reverse(s.begin(),s.end());
   T t;int sp=-1;for(char ch:s){t.add(sp);int me=t.par.size()-1;t.last=me;if(ch>='1'){t.add(me);int l=t.par.size()-1;if(ch=='2')t.add(l);if(ch=='3'){t.add(l);t.add(l);}}sp=me;}
   t.pl.assign(n,0);t.ua.assign(t.A,0);t.ub.assign(t.B,0);t.us.assign(n,0);int Z=t.sd[t.last]?t.B:t.A;t.hit.assign(t.A,vector<char>(Z,0));t.go(0);
   for(int p=0;p<t.A;p++)for(int q=0;q<Z;q++){pairs++;bool x=r[p]>>q&1;if(x&&!t.hit[p][q])wrong++;if(!x&&t.hit[p][q])miss++;}}fclose(f);printf("n<=%d pairs %ld wrong %ld missing %ld\n",n,pairs,wrong,miss);fflush(stdout);}}
