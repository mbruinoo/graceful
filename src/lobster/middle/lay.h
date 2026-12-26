// Stacked layouts: cut a word of class K into r pieces, stack them in some order, let every cut edge take the one free sum at a layer border.
// Pieces are allowed only pairs of places that are known: exact tables up to 25 nodes, Statement T (minus the pairs parity excludes) from 26 on.
#pragma once
#include "../anyletters/common.h"
#include <unordered_map>
static unordered_map<u64,vector<unsigned>> TAB[26];
static u64 code(const string&w){u64 z=1;for(char c:w)z=z<<2|(c-'0');return z;}
static void loadtabs(const char*dir){for(int n=1;n<=25;n++){ifstream f(string(dir)+"/L"+to_string(n),ios::binary);u64 z;int A;while(f.read((char*)&z,8)){f.read((char*)&A,4);vector<unsigned> r(A);f.read((char*)r.data(),4*A);TAB[n][z]=r;}}}
static bool IND=false; // true: pieces of 26 nodes or more may use every pair outside the corners (strong induction)
static bool inT0(int p,int q){int a=min(p,q),b=max(p,q);return a<=4&&!(a==0&&b<=4);}
struct Word{string w;int L;vector<int> A,B; // A[i],B[i]: nodes of the first i letters on side 0 / 1
 Word(const string&s):w(s),L(s.size()),A(L+1),B(L+1){for(int i=0;i<L;i++){int l=w[i]-'0',own=l==2?2:1,oth=l?1:0;A[i+1]=A[i]+(i&1?oth:own);B[i+1]=B[i]+(i&1?own:oth);}}
 bool gaps=false; vector<int> gp; // gp: prefix count of gap letters
 // word with gaps: g[k] = (nodes on side 0, on side 1) of the k-th gap ('G' or 'GG')
 Word(const string&s,const vector<array<int,2>>&g):w(s),L(s.size()),A(L+1),B(L+1),gaps(true),gp(L+1){int k=0;for(int i=0;i<L;i++){gp[i+1]=gp[i];if(w[i]=='G'){gp[i+1]++;bool sec=i&&w[i-1]=='G';A[i+1]=A[i]+(sec?0:g[k][0]);B[i+1]=B[i]+(sec?0:g[k][1]);if(!sec)k++;continue;}int l=w[i]-'0',own=l==2?2:1,oth=l?1:0;A[i+1]=A[i]+(i&1?oth:own);B[i+1]=B[i]+(i&1?own:oth);}}
 bool cutok(int i)const{return i<=0||i>=L||!(w[i-1]=='G'&&w[i]=='G');}
 int c(int s,int i,int j)const{return s?B[j]-B[i]:A[j]-A[i];} int n(int i,int j)const{return c(0,i,j)+c(1,i,j);}
 mutable unordered_map<u64,char> memo; mutable unordered_map<int,char> bnd; mutable unordered_map<int,const vector<unsigned>*> tp;
 // all ways to fill the unread gap of piece i..j-1; from 25 nodes on only those that make it parity-type (only then can parity exclude a pair); SM = shortest forbidden stretch
 int SM=10;
 // pairs that every way to fill the unread letters of a piece of at most 25 nodes allows (exact tables)
 int RESTMAX=getenv("RM")?atoi(getenv("RM")):25; mutable unordered_map<int,vector<unsigned>> ev;
 const vector<unsigned>&every(int i,int j)const{int k=i*256+j;auto it=ev.find(k);if(it!=ev.end())return it->second;static thread_local unordered_map<string,vector<unsigned>> EV;int e=ygap;while(e<L&&w[e]=='G')e++;string key=w.substr(i,ygap-i)+"|"+w.substr(e,j-e)+"|"+to_string(A[e]-A[ygap])+","+to_string(B[e]-B[ygap])+","+char('0'+(ygap&1))+char('0'+(e&1));auto jt=EV.find(key);if(jt==EV.end()){vector<unsigned> r(c(i&1,i,j),~0u);for(auto&Y:danger(i,j)){auto q=TAB[n(i,j)].find(code(Y));if(q==TAB[n(i,j)].end()){fprintf(stderr,"no table %s\n",Y.c_str());exit(1);}for(size_t x=0;x<r.size();x++)r[x]&=q->second[x];}jt=EV.emplace(key,r).first;}return ev[k]=jt->second;}
 int near=0; // near > 0: in a piece with a large gap only places at most this far from an extreme count (then a layout does not depend on the large sizes)
 static bool stretch(const string&x,int a,int b){bool one=true,alt=true;for(int t=a;t<b;t++){if(x[t]!='1')one=false;if(x[t]=='1'||(t>a&&x[t]==x[t-1]))alt=false;}return one||alt;}
 const vector<string>&danger(int i,int j)const{static thread_local unordered_map<string,vector<string>> DC;int e=ygap;while(e<L&&w[e]=='G')e++;int ra=A[e]-A[ygap],rb=B[e]-B[ygap];string pre=w.substr(i,ygap-i),post=w.substr(e,j-e);bool all=n(i,j)<=25;string key=pre+"|"+post+"|"+to_string(ra)+","+to_string(rb)+","+char('0'+(ygap&1))+char('0'+(e&1))+to_string(SM);auto it=DC.find(key);if(it!=DC.end())return it->second;vector<string>&o=DC[key];
  function<void(string&,int,int,int)> rec=[&](string&x,int a,int b,int s){int m=x.size();if(!all&&m>6&&!stretch(x,3,m-3))return;if(m>=SM&&stretch(x,m-SM,m))return;if(m>2&&x.compare(m-3,3,"000")==0)return;if(a==0&&b==0){if(s!=(e&1))return;string y=x+post;if(y.find("000")!=string::npos)return;for(int t=0;t+SM<=(int)y.size();t++)if(stretch(y,t,t+SM))return;if(all||(int)y.size()<=6||stretch(y,3,y.size()-3))o.push_back(y);return;}
   for(char c='0';c<'3';c++){int own=c=='2'?2:1,oth=c>'0'?1:0,x0=s?oth:own,x1=s?own:oth;if(x0>a||x1>b)continue;x+=c;rec(x,a-x0,b-x1,s^1);x.pop_back();}};
  string x=pre;rec(x,ra,rb,ygap&1);return o;}
 static bool exc(const string&Y,int e,int f){static thread_local unordered_map<string,char> EC;string k=Y+","+to_string(e)+","+to_string(f);auto it=EC.find(k);if(it!=EC.end())return it->second;return EC[k]=excluded(Tree(Y),e,f);}
 int ygap=-1,ybig=38;bool yfree=false; // ygap >= 0: letter index of a short gap. A piece holding it needs ybig nodes (then it cannot be parity-type), or 19 nodes, 9 letters or more (so 3 or more in its middle) and read letters (outside its first and last 3) that break both kinds of stretch
 bool yok(int i,int j)const{int m=n(i,j);int f3=0,l3=0;for(int t=i;t<i+3;t++)f3+=t<min(ygap,j)?w[t]-'0'+1:3;{int e=ygap;while(e<L&&w[e]=='G')e++;for(int t=j-1;t>j-4;t--)l3+=t>=e&&t<j?w[t]-'0'+1:3;}if(m>=ybig-18+f3+l3&&m>=25)return true;if(m<19)return false;if(m<25&&(j-i)-(L>ygap+1&&w[ygap+1]=='G'?2:1)+(n(ygap,ygap+1)+2)/3<9)return false;if(yfree)return true;bool one=true,alt=true;auto run=[&](int x,int y){for(int t=x;t<y;t++){if(w[t]!='1')one=false;if(w[t]=='1'||(t>x&&w[t]==w[t-1]))alt=false;}};int e=ygap;while(e<L&&w[e]=='G')e++;run(i+3,min(ygap,j));run(e,j-3);return !one&&!alt;}
 bool boundish(int i,int j)const{int k=i*256+j;auto it=bnd.find(k);if(it!=bnd.end())return it->second;bool one=true,alt=true;for(int t=i+3;t<j-3;t++){if(w[t]!='1')one=false;if(w[t]=='1'||(t>i+3&&w[t]==w[t-1]))alt=false;}return bnd[k]=one||alt;}
 // piece i..j-1, first spine node on place e of its side, last on f of its side (places inside the piece)
 bool ok(int i,int j,int e,int f)const{int s=i&1,t=(j-1)&1,S=c(s,i,j),R=c(t,i,j);if(e<0||f<0||e>=S||f>=R)return false;if(gaps){if(!cutok(i)||!cutok(j))return false;if(gp[j]>gp[i]&&ygap>=0&&i<=ygap&&ygap<j&&n(i,j)<=25){int q=ygap;while(q<L&&w[q]=='G')q++;if(A[q]-A[ygap]+B[q]-B[ygap]<=RESTMAX){if(s==t&&e==f)return false;return every(i,j)[e]>>f&1;}}
  if(gp[j]>gp[i]&&ygap>=0&&i<=ygap&&ygap<j&&!yok(i,j)){if(n(i,j)<19||!(inT0(e,f)||inT0(S-1-e,R-1-f)))return false;if(n(i,j)<25){int q=ygap;while(q<L&&w[q]=='G')q++;if(A[q]-A[ygap]+B[q]-B[ygap]>14)return false;}for(auto&Y:danger(i,j))if(exc(Y,e,f))return false;}if(near&&gp[j]>gp[i]&&((S>2000&&e>near&&e<S-1-near)||(R>2000&&f>near&&f<R-1-near)))return false;if(gp[j]>gp[i])return !(s==t&&e==f)&&(inT0(e,f)||inT0(S-1-e,R-1-f));}if(j==i+1)return e==f&&(w[i]=='2'||e==0);if(s==t&&e==f)return false;
  int n_=n(i,j);if(n_<=25){int k=i*256+j;auto it=tp.find(k);const vector<unsigned>*r;if(it==tp.end()){auto q=TAB[n_].find(code(w.substr(i,j-i)));if(q==TAB[n_].end()){fprintf(stderr,"no table %s\n",w.substr(i,j-i).c_str());exit(1);}r=tp[k]=&q->second;}else r=it->second;return (*r)[e]>>f&1;}
  if(IND){if((min(e,f)==0&&max(e,f)<=4)||(min(S-1-e,R-1-f)==0&&max(S-1-e,R-1-f)<=4))return false;}else if(!inT0(e,f)&&!inT0(S-1-e,R-1-f))return false;if(!boundish(i,j))return true;
  u64 k=((((u64)i<<8|j)<<8|e)<<8)|f;auto it=memo.find(k);if(it!=memo.end())return it->second;return memo[k]=!excluded(Tree(w.substr(i,j-i)),e,f);}
};
struct Lay{int r;int cut[8];int ord[7];int bd[7];int e[7],f[7];}; // piece t = letters cut[t]..cut[t+1]-1, layer ord[t], link t at border bd[t]
struct Reach{const Word&W;int p,q;Lay g;int off[2][8],N[8];int lo[7][2]; vector<array<int,2>> last;
 Reach(const Word&w,int p,int q):W(w),p(p),q(q){}
 bool chain(int t,int e){int i=g.cut[t],j=g.cut[t+1];g.e[t]=e;int s=(j-1)&1;if(t==g.r-1){int f=q-lo[t][s];g.f[t]=f;return W.ok(i,j,e,f);}
  int R=W.c(s,i,j);for(int f=0;f<R;f++){if(W.gaps&&f==9&&R>18)f=R-9;if(!W.ok(i,j,e,f))continue;g.f[t]=f;for(int b=0;b<g.r-1;b++){bool us=false;for(int u=0;u<t;u++)if(g.bd[u]==b)us=true;if(us)continue;int y=N[b]-1-(f+lo[t][s])-lo[t+1][1-s];if(y<0)continue;g.bd[t]=b;if(chain(t+1,y))return true;}}return false;}
 bool tryorder(){int inv[7];for(int t=0;t<g.r;t++)inv[g.ord[t]]=t;int a=0,b=0;for(int l=0;l<g.r;l++){int t=inv[l];lo[t][0]=a;lo[t][1]=b;a+=W.c(0,g.cut[t],g.cut[t+1]);b+=W.c(1,g.cut[t],g.cut[t+1]);N[l]=a+b;}
  int e=p-lo[0][0];if(e<0||e>=W.c(0,g.cut[0],g.cut[1]))return false;int s=(W.L-1)&1;int f=q-lo[g.r-1][s];if(f<0||f>=W.c(s,g.cut[g.r-1],W.L))return false;return chain(0,e);}
 bool orders(){for(int t=0;t<g.r;t++)g.ord[t]=t;do{if(tryorder())return true;}while(next_permutation(g.ord,g.ord+g.r));return false;}
 bool cuts(int t){if(t==g.r){g.cut[t]=W.L;return orders();}for(int c=g.cut[t-1]+1;c<=W.L-(g.r-t);c++){g.cut[t]=c;if(cuts(t+1))return true;}return false;}
 bool run(int r){g.r=r;g.cut[0]=0;return cuts(1);}
};
static string show(const Word&W,const Lay&g){string s;for(int t=0;t<g.r;t++){s+=W.w.substr(g.cut[t],g.cut[t+1]-g.cut[t])+"["+to_string(g.ord[t])+":"+to_string(g.e[t])+","+to_string(g.f[t])+"]"+(t<g.r-1?" -"+to_string(g.bd[t])+"- ":"");}return s;}
static string randword(mt19937&g,int n,int kind){string w;int m=0;while(m<n){char c;int z=g()%10;switch(kind){case 0:c='0'+g()%3;break;case 1:c=z<7?'1':'0'+g()%3;break;case 2:c=z<8?((w.size()&1)?'2':'0'):'0'+g()%3;break;/*heavy side*/case 3:{bool h=m<n/2;bool ev=w.size()&1;c=z<9?((ev==h)?'0':'1'):'0'+g()%3;break;}case 4:{bool h=m<n/2;bool ev=w.size()&1;c=z<9?((ev==h)?'2':'1'):'0'+g()%3;break;}default:c='0'+g()%2;}
  if(c=='0'&&w.size()>1&&w[w.size()-1]=='0'&&w[w.size()-2]=='0')c='1';if(m+c-'0'+1>n)c='0'+(n-m-1);if(c=='0'&&w.size()>1&&w[w.size()-1]=='0'&&w[w.size()-2]=='0'){return randword(g,n,kind);}w+=c;m+=c-'0'+1;}return w;}
