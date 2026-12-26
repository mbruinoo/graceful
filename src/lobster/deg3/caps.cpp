#include "tabs.h"
#include "small_solver.h"
#include <thread>
#include <atomic>
#include <mutex>
Tabs T;u64 In[2];const int QM=30;int N0=35,C=16,LET=3;bool inT(int p,int q){return min(p,q)<=4&&!(min(p,q)==0&&max(p,q)<=4);}
bool low(int p,int q){return max(p,q)<=5&&inT(p,q);} // places 0..5 exist on both sides of every word with 19 or more nodes (sides.py)
struct X{int n=0,P=0,G[2]={0,0};array<u64,16> r{};};unordered_map<u64,X> E;const X*ex_(const string&w){auto it=E.find(Tabs::code(w));return it==E.end()?0:&it->second;}
typedef array<u64,24> OK;struct Op{bool cut;u64 st;OK o;};
Op okof(const string&y,bool par){Op R;R.cut=false;R.st=0;Tree X(y);int sd=(y.size()-1)&1;for(int d=0;d<24;d++){R.o[d]=0;if(d<X.S[0])for(int r=0;r<X.S[sd];r++)if(inT(d,r)&&(sd||d!=r)){if(par&&excluded(X,d,r))R.cut=true;else R.o[d]|=1ull<<r;}}
 for(size_t i=0;i<T.W.size();i++)if(T.W[i][0]==sd){int a=T.W[i][1],b=T.W[i][2];if((a>0&&R.o[a-1]>>b&1)||(b>0&&R.o[a]>>(b-1)&1))R.st|=1ull<<i;}return R;}
bool shape(const string&w){int L=w.size();if(L<8)return true;bool one=true,alt=true;for(int i=3;i<L-3;i++){if(w[i]!='1')one=false;if(w[i]=='1'||(i>3&&w[i]==w[i-1]))alt=false;}return one||alt;}
typedef bitset<5*(QM+1)> P;int s;P failP;map<int,string> exF;
P cutmask(const string&w){P m;auto z=ex_(w);if(!z)return m;auto&x=*z;bool same=((s+w.size())&1)==0;for(int p=0;p<5;p++)for(int q=1;q<=QM;q++){int r=q-x.G[s];if(r<0)continue;for(int d=0;d<6;d++)if((x.r[p]>>d&1)&&inT(d,r)&&!(same&&d==r)){m[p*(QM+1)+q]=1;break;}}return m;}
// larger blocks (17..B nodes), found by search when needed, kept in extra[x|y|s] and written out; the state may be any with a closing pair in T
struct Ext{int p,q,a,b;vector<int> pl;};map<string,vector<Ext>> extra;int B=0;const char*ALPH=getenv("ALPH");long SAMP=getenv("SAMPLE")?atol(getenv("SAMPLE")):0,tested=0;long leaves=0,EF=getenv("EFFORT")?atol(getenv("EFFORT")):4000;long asked=0,nof=0;mt19937 gen(5);set<string> dead;
bool closes(int s2,int a,int b){return (a>0&&low(a-1,b)&&(s2||a-1!=b))||(b>0&&low(a,b-1)&&(s2||a!=b-1));}
bool larger(const string&U,const string&V,int p,int q){string ks=char('0'+s)+to_string(p)+","+to_string(q)+" ";vector<array<int,3>> o;for(size_t i=1;i<=U.size();i++)for(size_t j=1;j<=V.size();j++){int k=nodes(U.substr(0,i))+nodes(V.substr(0,j));if(k>KW&&k<=B)o.push_back({k,(int)i,(int)j});}sort(o.begin(),o.end());
 for(auto&z:o){auto it=extra.find(U.substr(0,z[1])+"|"+V.substr(0,z[2])+"|"+char('0'+s));if(it!=extra.end())for(auto&e:it->second)if(e.p==p&&e.q==q)return true;}
 for(auto&z:o){string x=U.substr(0,z[1]),y=V.substr(0,z[2]),key=x+"|"+y+"|"+char('0'+s);if(!dead.insert(ks+key).second)continue;int s2=(s+x.size()+y.size())&1;for(int a=0;a<8;a++)for(int b=0;b<8;b++)if(!(s2==0&&a==b)&&closes(s2,a,b)){asked++;Two F(x,y,s,gen);if(F.run(p,q,a,b,EF,3)){extra[key].push_back({p,q,a,b,F.pl});return true;}}}nof++;return false;}
P hit(int x,int y){P m;const u64*e=T.get(x,y,s);if(!e)return m;int s2=(s+T.ws[x].size()+T.ws[y].size())&1;for(int p=0;p<5;p++)for(int q=1;q<J;q++)if(e[p*J+q]&In[s2])m[p*(QM+1)+q]=1;return m;}
void rec(string U,string V,bool lo,bool ro,vector<int>&pu,vector<int>&pv,P pp,int cap){if(!getenv("COUNT"))pp&=~failP;if(pp.none())return;int a=nodes(U),b=nodes(V);bool l=lo&&(!ro||a<=b);if(!lo&&!ro){leaves+=pp.count();if(SAMP){static mt19937 g0(1);if(g0()%SAMP)return;tested+=pp.count();}if(B)for(int i=0;i<(int)P().size();i++)if(pp[i]&&larger(U,V,i/(QM+1),i%(QM+1)))pp[i]=0;failP|=pp;for(int i=0;i<(int)P().size();i++)if(pp[i]&&!exF.count(i))exF[i]=U+" ... "+string(V.rbegin(),V.rend());return;}
 for(char q='0';q<='0'+LET;q++){if(ALPH&&!strchr(ALPH,q))continue;string x=(l?U:V)+q;if(!R000&&x.find("000")!=string::npos)continue;int k=T.id(x);P p2=pp;if(l)p2&=~cutmask(x);if(k<0){bool more=nodes(x)<C;rec(l?x:U,l?V:x,l?more:lo,l?ro:more,pu,pv,p2,cap);continue;}for(int z:l?pv:pu)p2&=~hit(l?k:z,l?z:k);(l?pu:pv).push_back(k);rec(l?x:U,l?V:x,lo,ro,pu,pv,p2,cap);(l?pu:pv).pop_back();}}
// Part 1 test (from ../anyletters/far.cpp): letters 0..LET, all pairs p = 0..4, q >= 1 of T, rests taken as free of parity.
// Is there a finite list of blocks (table to K nodes, single ones to B) and cuts (to C) that every way of reading letters meets?
// usage: caps K blocktable TABDIR states LET C B out      BARE=1: bare runs of any length
int main(int c,char**v){KW=atoi(v[1]);T.states(v[4]);T.load(v[2]);LET=atoi(v[5]);C=atoi(v[6]);B=atoi(v[7]);
 for(int n=1;n<=C;n++){ifstream f(string(v[3])+"/L"+to_string(n),ios::binary);if(!f)abort();u64 z;int A;vector<unsigned> r;while(f.read((char*)&z,8)){f.read((char*)&A,4);r.resize(A);f.read((char*)r.data(),4*A);string w;for(int i=(63-__builtin_clzll(z))/2-1;i>=0;i--)w+=char('0'+(z>>(2*i)&3));Tree Q(w);X&x=E[z];x.n=n;x.P=Q.S[(w.size()-1)&1];x.G[0]=Q.S[0];x.G[1]=Q.S[1];if(A!=Q.S[0])abort();for(int p=0;p<16&&p<A;p++)for(int q=0;q<x.P;q++)if(r[p]>>q&1)x.r[p]|=1ull<<(x.P-1-q);}}
 for(size_t i=0;i<T.W.size();i++){int s=T.W[i][0],a=T.W[i][1],b=T.W[i][2];if((low(a-1,b)&&(s||a-1!=b))||(low(a,b-1)&&(s||a!=b-1)))In[s]|=1ull<<i;}
 for(s=0;s<2;s++){P all;for(int p=0;p<5;p++)for(int q=1;q<=QM;q++)if(inT(p,q)&&(s||p!=q))all[p*(QM+1)+q]=1;if(getenv("PAIR")){int S0,p0,q0;sscanf(getenv("PAIR"),"%d,%d,%d",&S0,&p0,&q0);all.reset();if(S0==s)all[p0*(QM+1)+q0]=1;}failP.reset();exF.clear();nof=0;vector<int> a,b;rec("","",true,true,a,b,all,15);printf("s%d: pairs %zu, failing %zu; larger blocks so far %zu, endings without one %ld of %ld (tested %ld):",s,all.count(),failP.count(),extra.size(),nof,leaves,tested);int z=0;for(auto&k:exF)if(z++<14)printf(" (%d,%d) %s;",k.first/(QM+1),k.first%(QM+1),k.second.c_str());puts("");fflush(stdout);}
 map<int,int> sz;FILE*f=fopen(v[8],"w");for(auto&k:extra)for(auto&e:k.second){fprintf(f,"%s %d %d %d %d :",k.first.c_str(),e.p,e.q,e.a,e.b);for(int z:e.pl)fprintf(f," %d",z);fprintf(f,"\n");sz[e.pl.size()]++;}fclose(f);printf("larger blocks by size:");for(auto&k:sz)printf(" %d:%d",k.first,k.second);puts("");return 0;}
