// umin.cpp: the small piece U = u (bare spine node) + the first m letters of the stretch S.
// Wanted: an alpha-labelling with u on place d, |u's side| = d+p+1 (so u is at depth p), last spine node x' at depth delta,
// d,p in {1..4}, delta in 0..DMAX. For every class-D start of S, find such m of each parity (x' colour = parity of m).
// usage: umin [maxm=12] [dmax=6]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "../solve.h"
int MAXM=12,DMAX=6,ONE=0; mt19937 rng(1);
struct R{int d,p,dl;bool ok=false;vector<int> pl;};
map<string,R> memo;
R look(const string&w){auto it=memo.find(w);if(it!=memo.end())return it->second;R r;Tree t("0"+w);int m=w.size();int s=m&1;
 int A=t.sz[0];for(int dl=0;dl<=DMAX&&!r.ok;dl++)for(int d=0;d<=4&&!r.ok;d++){int p=A-1-d;if(p<0||p>4)continue;int q=t.sz[s]-1-dl;if(q<0)continue;if(s==0&&q==d)continue;
  Demand D;D.add(t.sp[0],d);D.add(t.sp[m],q);vector<int> pl;int z=solve(t,D,rng,200000,&pl);if(z==1){r={d,p,dl,true,pl};}}
 return memo[w]=r;}
long leaves=0,bad=0;int deepest=0;vector<string> badw;set<pair<int,int>> dps;
void go(string&w,int have){if(w.size()){R r=look(w);if(r.ok){have|=1<<(w.size()&1);dps.insert({r.d,r.p});}}
 if(have==3||(ONE&&have)){leaves++;deepest=max(deepest,(int)w.size());return;}
 if((int)w.size()>=MAXM){bad++;if(badw.size()<30)badw.push_back(w+" have="+to_string(have));return;}
 for(char c='0';c<='3';c++){if(c=='0'&&w.size()>1&&w[w.size()-1]=='0'&&w[w.size()-2]=='0')continue;w+=c;go(w,have);w.pop_back();}}
int main(int c,char**v){if(c>1)MAXM=atoi(v[1]);if(c>2)DMAX=atoi(v[2]);if(c>3)ONE=atoi(v[3]);string w;go(w,0);
 printf("maxm=%d dmax=%d: leaves=%ld unresolved=%ld deepest=%d searched=%zu\n",MAXM,DMAX,leaves,bad,deepest,memo.size());for(auto&s:badw)puts(s.c_str());
 FILE*f=fopen("utable.txt","w");for(auto&kv:memo)if(kv.second.ok){fprintf(f,"%s %d %d %d",kv.first.c_str(),kv.second.d,kv.second.p,kv.second.dl);for(int x:kv.second.pl)fprintf(f," %d",x);fprintf(f,"\n");}fclose(f);}
