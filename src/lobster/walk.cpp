// walk.cpp: long lobster words (letters 0,1,2, no 000) without listing them. Prefixes with the same behaviour are merged.
// State of a prefix w: its last steps (at most TN nodes), and for every cut in there the sizes of the two sides of the part before the cut
// and, for p = 0,1,2, the set of places a of its last step such that (first on p, last on a) is met by the exact tables and joins.
// Read out: for each n the smallest q0 such that every (p<=2, q>=q0) is met for every word outside the parity-bound families.
// usage: walk TABLEPREFIX B TN NMAX
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "solve.h"
static U code(const string&w){U c=1;for(char x:w)c=c*4+(x-'0');return c;}
static string str(U c){string s;while(c>1){s+=char('0'+(c&3));c>>=2;}reverse(s.begin(),s.end());return s;}
static unordered_map<U,vector<u32>> S;
struct Cut{unsigned char len,gl,go,pad;U m[3];}; // len = steps after this cut inside the kept suffix; gl, go = side of the last step before the cut, other side
struct St{string suf;unsigned char f;vector<Cut> c;}; // f: bits 0-3: bulk (steps before the suffix, first two steps aside) has two-node / other node on the side of ... parity of the word end
static string key(const St&s){string k=s.suf;k+='|';k+=char(s.f);for(auto&c:s.c)k.append((const char*)&c,sizeof(Cut));return k;}
struct Pi{int n,A,B,Ao;bool same;vector<u32> t;int sl[2];}; // piece: sides relative to first; B = side of last
int main(int c,char**v){string pre=v[1];int B0=atoi(v[2]),TN=atoi(v[3]),NM=atoi(v[4]);vector<vector<U>> W(B0+1);
 for(int n=1;n<=B0;n++){FILE*f=fopen((pre+to_string(n)).c_str(),"rb");U w;int A;while(fread(&w,8,1,f)==1){if(fread(&A,4,1,f)!=1)abort();vector<u32> r(A);if((int)fread(r.data(),4,A,f)!=A)abort();S[w]=r;W[n].push_back(w);}fclose(f);}
 unordered_map<string,Pi> pc;auto piece=[&](const string&w)->const Pi&{auto it=pc.find(w);if(it!=pc.end())return it->second;Pi p;Tree g(w);p.n=g.n;p.A=g.sz[0];p.same=(w.size()&1);p.B=p.same?g.sz[0]:g.sz[1];p.Ao=g.sz[1];p.t=S.at(code(w));return pc.emplace(w,p).first->second;};
 // join prefix cut x with suffix piece y: adds to masks of w
 auto join=[&](const Cut&x,const Pi&y,Cut&w){// y's first step is on the side x.go; last of y on side: same as first -> x.go else x.gl
   int gx=y.same?x.go:x.gl; // nodes of x on side of w's last step
   for(int p=0;p<3;p++){for(U m=x.m[p];m;m&=m-1){int d=x.gl-1-__builtin_ctzll(m);if(d<y.A)w.m[p]|=(U)y.t[d]<<gx;}}};
 auto mk=[&](const string&w){St s;int L=w.size();vector<int> pn(L+1,0);for(int i=0;i<L;i++)pn[i+1]=pn[i]+1+w[i]-'0';int a=L;while(a>0&&pn[L]-pn[a-1]<=TN)a--;if(a==0)a=1;s.suf=w.substr(a);s.f=0;
   for(int k=a;k<=L;k++){Tree g(w.substr(0,k));auto&t=S.at(code(w.substr(0,k)));Cut x;memset(&x,0,sizeof x);x.len=L-k;x.gl=g.sz[(k-1)&1];x.go=g.sz[k&1];for(int p=0;p<3;p++)x.m[p]=p<(int)t.size()?t[p]:0;s.c.push_back(x);}
   // flags: steps 2..a-1 (0-based), side relative to parity of step index vs last step
   for(int i=2;i<a;i++){int r=(L-1-i)&1;auto add=[&](int side,bool two){s.f|=1<<(2*side+(two?0:1));};add(r,w[i]=='0');if(w[i]=='1')add(!r,false);if(w[i]=='2'){add(!r,true);add(r,false);}}return s;};
 auto full=[&](const St&s,bool&det){int f=s.f;int L=s.suf.size();for(int i=0;i<L-2;i++){int r=(L-1-i)&1;auto add=[&](int side,bool two){f|=1<<(2*side+(two?0:1));};add(r,s.suf[i]=='0');if(s.suf[i]=='1')add(!r,false);if(s.suf[i]=='2'){add(!r,true);add(r,false);}}det=!((f&3)==3||(f&12)==12);};
 vector<vector<St>> Q(NM+4);for(int n=max(1,B0-2);n<=B0;n++){unordered_set<string> h;for(U w:W[n]){string x=str(w);if(x.size()<3)continue;St s=mk(x);if(h.insert(key(s)).second)Q[n].push_back(s);}}
 auto report=[&](int n){map<int,long> bad;long det=0;map<int,string> ex;int top=0;for(auto&s:Q[n]){bool dt;full(s,dt);if(dt){det++;continue;}auto&w=s.c.back();for(int p=0;p<3;p++)for(int q=0;q<w.gl;q++)if(!(w.m[p]>>q&1)){int g=w.gl-1-q;if(g==0&&false)continue;if(!bad[q]++)ex[q]=s.suf+" p="+to_string(p)+" G="+to_string(w.gl)+" H="+to_string(w.go);}}
   printf("n=%d states=%zu bound=%ld  missed at q:",n,Q[n].size(),det);for(auto&x:bad)printf(" %d:%ld",x.first,x.second);if(bad.size())printf("  e.g. %s",ex[bad.rbegin()->first].c_str());puts("");fflush(stdout);};
 for(int n=max(1,B0-2);n<=B0;n++)report(n);
 for(int n=B0+1;n<=NM;n++){unordered_map<string,int> h;for(int l=0;l<3;l++)for(auto&s:Q[n-1-l]){int L=s.suf.size();if(!l&&L>1&&s.suf[L-1]=='0'&&s.suf[L-2]=='0')continue;string suf=s.suf+char('0'+l);Cut w;memset(&w,0,sizeof w);auto&la=s.c.back();w.gl=la.go+1+(l==2);w.go=la.gl+(l>=1);
     for(auto&x:s.c)join(x,piece(suf.substr(s.suf.size()-x.len)),w);
     // sizes for new state: drop cuts whose suffix is too long
     St t;t.f=((s.f&3)<<2)|(s.f>>2);int cut=0,tn=0;for(char ch:suf)tn+=1+ch-'0';while(tn>TN&&cut<(int)suf.size()){int i=cut;int r=((int)suf.size()-1-i)&1;auto add=[&](int side,bool two){t.f|=1<<(2*side+(two?0:1));};add(r,suf[i]=='0');if(suf[i]=='1')add(!r,false);if(suf[i]=='2'){add(!r,true);add(r,false);}tn-=1+suf[i]-'0';cut++;}
     t.suf=suf.substr(cut);for(auto x:s.c){x.len++;if(x.len<=t.suf.size())t.c.push_back(x);}t.c.push_back(w);string k=key(t);if(h.emplace(k,1).second)Q[n].push_back(t);}
   report(n);if(n-3>=0){vector<St>().swap(Q[n-3]);}}
}
