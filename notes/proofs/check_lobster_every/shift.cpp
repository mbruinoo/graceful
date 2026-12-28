// shift: Lemma W.  For every node v (letter, offset) and ALL surroundings: four neighbouring values of
//   kappa = (place of v in B) - (nodes of B on v's side outside v's letter)     [type 0]
//   kappa = (place of v in B) - (nodes of B on v's side right of v's letter)    [type 1]
// are offered by windows B round v (B = v's letter alone allowed), with the first spine node of B at measure 0..KM and the last at place 0..KM.
// type 0: first spine node by place; type 1: first spine node by depth.   (nodes off the spine; windows of more than N nodes, to 18 nodes outside v's letter, by single searches with measures 0..4)   shift N KM [CERT] : windows of at most N nodes, all labellings listed.
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "../../../src/lobster/solve.h"
struct All{const Tree&t;Solver s;function<void(const vector<int>&)> f;static mt19937&r0(){static thread_local mt19937 r(1);return r;}
 All(const Tree&t):t(t),s(t,r0(),~0ull){}
 void rec(int lo,int hi){while(lo<=hi&&s.res[lo])lo++;if(lo>hi){f(s.pl);return;}vector<array<int,3>> o;s.opts(lo,o);vector<int> un;for(auto&e:o){bool ok=e[2]<0?s.put(e[0],e[1],un,lo,hi):s.put(e[0],e[1],un,lo,hi)&&s.put(e[2],lo-e[1],un,lo,hi);if(ok&&s.res[lo])rec(lo,hi);s.undo(un);}}};
static unordered_map<string,array<vector<U>,2>> T; // word -> per type, per node: mask of kappa+40
static mutex mu;static int KM=4;static map<string,vector<int>> ex;static FILE*cert=0;static set<string> done_;
static string ky(const string&w,int x,int k,int ty){return w+" "+to_string(x)+" "+to_string(ty)+" "+to_string(k);}

static void build(int N){vector<string> W;for(int n=1;n<=N;n++){string s;function<void(int)> r=[&](int left){if(!left){W.push_back(s);return;}for(int l=0;l<4&&l<left;l++){if(l==0&&s.size()>=2&&s[s.size()-1]=='0'&&s[s.size()-2]=='0')continue;s.push_back('0'+l);r(left-l-1);s.pop_back();}};r(n);}
 for(auto&w:W)T[w]={};atomic<size_t> nx(0);auto f=[&](){for(;;){size_t i=nx++;if(i>=W.size())return;Tree t(W[i]);int L=W[i].size(),e=t.sp[0],g=t.sp[L-1];array<vector<U>,2> r;r[0].assign(t.n,0);r[1]=r[0];vector<int> out(t.n),outr(t.n);vector<int> own(t.n);{int x=0;for(int l=0;l<L;l++)for(int k=0;k<=W[i][l]-'0';k++)own[x++]=l;}for(int x=0;x<t.n;x++){int c=0,cr=0;for(int y=0;y<t.n;y++)if(t.side[y]==t.side[x]&&own[y]!=own[x])c++,cr+=own[y]>own[x];out[x]=c;outr[x]=cr;}
   map<string,vector<int>> mine;auto note=[&](int x,int k,int ty,const vector<int>&p,int sw){if(!cert||(r[ty][x]>>(k+40)&1))return;vector<int> q=p;if(sw)swap(q[x],q[sw-1]);mine[ky(W[i],x,k,ty)]=q;};auto hit=[&](const vector<int>&p){if(p[g]>KM)return;for(int ty=0;ty<2;ty++){int a=ty?t.sz[t.side[e]]-1-p[e]:p[e];if(a>KM)continue;for(int x=0;x<t.n;x++){const auto&u=ty?outr:out;note(x,p[x]-u[x],ty,p,0);r[ty][x]|=1ull<<(p[x]-u[x]+40);if(t.twin[x]>=0){int y=t.twin[x];note(x,p[y]-u[x],ty,p,y+1);r[ty][x]|=1ull<<(p[y]-u[x]+40);note(y,p[x]-u[y],ty,p,x+1);r[ty][y]|=1ull<<(p[x]-u[y]+40);}}}};
   if(t.n==1)hit(vector<int>(1,0));else{All a(t);a.f=hit;a.rec(0,t.n-2);}lock_guard<mutex> l(mu);T[W[i]]=r;for(auto&z:mine)ex[z.first]=z.second;}};vector<thread> h;for(int k=0;k<4;k++)h.emplace_back(f);for(auto&x:h)x.join();}
static int NN,offs,ty,XN=18;static map<string,char> xm;static mt19937 rg(5);static long nx_=0;
// one more value kappa from a larger window (NN < nodes <= XN), each labelling found is tested from the definition in solve()
static bool extra(const string&w,int x,int k,int ty){string key=w+"/"+to_string(x)+"/"+to_string(k)+"/"+to_string(ty);auto it=xm.find(key);if(it!=xm.end())return it->second;Tree t(w);int L=w.size(),e=t.sp[0],g=t.sp[L-1],i=0,z=0,n=0;for(;i<L;i++){n+=w[i]-'0'+1;if(x<n)break;}int lo=n-(w[i]-'0'+1),out=0;for(int y=0;y<t.n;y++)if(t.side[y]==t.side[x]&&((y<lo&&!ty)||y>=n))out++;int c=k+out;bool r=false;if(c>=0&&c<t.sz[t.side[x]])for(int a=0;a<=4&&!r;a++)for(int b=0;b<=4&&!r;b++){int p=ty?t.sz[t.side[e]]-1-a:a;if(p<0||p>=t.sz[t.side[e]]||b>=t.sz[t.side[g]])continue;if(e==g||(t.side[e]==t.side[g]&&p==b)||(t.side[e]==t.side[x]&&p==c)||(t.side[g]==t.side[x]&&b==c))continue;Demand d;d.add(x,c);d.add(e,p);d.add(g,b);if(t.reason(d))continue;nx_++;vector<int> pl;r=solve(t,d,rg,20000,&pl)==1;if(r)ex[ky(w,x,k,ty)]=pl;}return xm[key]=r;}
static char vl;static long lv,op;static int big;static set<int> starts;
static int nod(const string&s,int k){int n=0;for(int i=0;i<k;i++)n+=s[i]-'0'+1;return n;}
static bool run4(U m,int&k0){U z=m&(m>>1)&(m>>2)&(m>>3);if(!z)return false;k0=__builtin_ctzll(z)-40;return true;}
// write the four labellings that close a reading
static void dump(const string&L,const string&R,int k0){if(!cert)return;for(int k=k0;k<k0+4;k++){bool f=false;for(int tot=0;tot<=XN&&!f;tot++)for(int a=0;a<=(int)L.size()&&!f;a++)for(int b=0;b<=(int)R.size()&&!f;b++)if(nod(L,a)+nod(R,b)==tot){string w(L.rbegin()+(L.size()-a),L.rend());w+=vl;w+=R.substr(0,b);auto it=ex.find(ky(w,nod(L,a)+offs,k,ty));if(it==ex.end())continue;f=true;if(!done_.insert(it->first).second)continue;fprintf(cert,"%s %d",it->first.c_str(),a);for(int p:it->second)fprintf(cert," %d",p);fputs("\n",cert);}if(!f){puts("dump: missing");exit(1);}}}
static void rec(string L,string R){U m=0;int k0;for(int tot=0;tot<=NN&&true;tot++)for(int a=0;a<=(int)L.size();a++)for(int b=0;b<=(int)R.size();b++){if(nod(L,a)+nod(R,b)!=tot)continue;string w(L.rbegin()+(L.size()-a),L.rend());w+=vl;w+=R.substr(0,b);auto it=T.find(w);if(it==T.end())continue;int x=nod(L,a)+offs;m|=it->second[ty][x];if(run4(m,k0)){lv++;big=max(big,tot+vl-'0'+1);starts.insert(k0);dump(L,R,k0);return;}}
 int nl=nod(L,L.size()),nr=nod(R,R.size());
 if(nl+nr>=14){for(int k=-7;k<=6;k++){if(m>>(k+40)&1)continue;U near_=(m>>(k+37))&0x7f;if(__builtin_popcountll(near_)<1)continue;bool ok=false;for(int tot=NN-3;tot<=XN&&!ok;tot++)for(int a=1;a<=(int)L.size()&&!ok;a++)for(int b=1;b<=(int)R.size()&&!ok;b++)if(nod(L,a)+nod(R,b)==tot){string w(L.rbegin()+(L.size()-a),L.rend());w+=vl;w+=R.substr(0,b);if(extra(w,nod(L,a)+offs,k,ty)){ok=true;big=max(big,tot+vl-'0'+1);}}if(ok){m|=1ull<<(k+40);if(run4(m,k0)){lv++;starts.insert(k0);dump(L,R,k0);return;}}}}if(nl+nr>2*NN){op++;if(op<=3)printf("   open %s %c %s\n",string(L.rbegin(),L.rend()).c_str(),vl,R.c_str());return;}
 for(int l=0;l<4;l++){string a=L,b=R;(nl<=nr?a:b)+=char('0'+l);string w(a.rbegin(),a.rend());w+=vl;w+=b;if(w.find("000")==string::npos)rec(a,b);}}
int main(int c,char**v){NN=atoi(v[1]);KM=atoi(v[2]);if(c>3)cert=fopen(v[3],"w");build(NN);bool all=true;for(const char*q:{"11","21","22","31","32"})for(ty=0;ty<2;ty++){vl=q[0];offs=q[1]-'0';lv=op=0;big=0;starts.clear();rec("","");printf("v = letter %c node %c type %d: readings %ld open %ld largest B %d first kappa",q[0],q[1],ty,lv,op,big);for(int s:starts)printf(" %d",s);puts("");if(op)all=false;}
 puts(all?"Lemma W: 0 open":"NOT complete");return !all;}
