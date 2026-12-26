// induct.cpp: from exact tables to M nodes to all longer lobster words (letters 0,1,2, no 000), knowing a long piece only by its size on each side
// and by the parity rule. Nothing about a longer word is searched; everything comes from the joining rule.
//  Family F: words with some demand excluded by parity (reason 1). T: all prefixes of words of F (F is closed under reversal).
//  R(class)[p] = places q such that EVERY word of the class (first step on the side of the last or not, G, H = nodes on the side of the last step, other)
//  meets (p,q), or parity excludes it. For words outside F "in R" means met. For words of T the test is made with the exact table or with parity.
//  A demand of a class is given up as soon as one word (a path of size counts) avoids every good cut.
//  With LIFT = file prefix, the tables of lift.cpp (every word listed, rows p < 5) are added at the sizes where they exist.
//  TAIL=1 (a hypothesis, not a result): words of T with the body 2 0 2 0 .. and more than M nodes meet every allowed pair outside the corner; TAIL=2: all words of T.
// usage: [LIFT=prefix] induct TABLEPREFIX M NMAX KSHOW
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "solve.h"
static const int NX=92;static int TAIL=getenv("TAIL")?atoi(getenv("TAIL")):0;
static string str(U c){string s;while(c>1){s+=char('0'+(c&3));c>>=2;}reverse(s.begin(),s.end());return s;}
static U rv(U x,int n){U r=0;for(int i=0;i<n;i++)if(x>>i&1)r|=1ull<<(n-1-i);return r;}
struct Cls{bool ex=false;vector<U> r,d;}; // r[p] mask of places of the last step, d[p] the same as depths
static Cls R[2][NX][NX];
struct Node{string w;int n,gl,go;bool same;int to[3]={-1,-1,-1};vector<U> r,d;}; // r[p]: available places (exact, or R and not parity-excluded)
static vector<Node> T;static map<string,int> tid;static vector<vector<int>> Tn; // by size
static void setd(vector<U>&r,vector<U>&d,int G){d.resize(r.size());for(size_t p=0;p<r.size();p++)d[p]=rv(r[p],G);}
static vector<U> parmask(const string&w){Tree g(w);int L=w.size(),A=g.sz[0],B=g.sz[(L-1)&1];vector<U> m(A,0);if(L==1){for(int p=0;p<A;p++)m[p]=0;return m;}
 for(int p=0;p<A;p++)for(int q=0;q<B;q++){if((L&1)&&p==q)continue;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);if(g.reason(d)==1)m[p]|=1ull<<q;}return m;}
static bool anyb(const vector<U>&m){for(U x:m)if(x)return true;return false;}
static int nodes(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
int main(int c,char**v){int M=atoi(v[2]),NM=atoi(v[3]),K=atoi(v[4]);unordered_map<string,vector<u32>> S;set<string> F;
 // family: listed for small sizes, and by shape (up to 3 steps, body, up to 3 steps) for all sizes
 vector<string> en{""};for(size_t i=0;i<en.size();i++)if(en[i].size()<3)for(char l='0';l<'3';l++)en.push_back(en[i]+l);
 auto bad0=[&](const string&w){return w.find("000")!=string::npos;};
 for(int body=0;body<3;body++)for(auto&a:en)for(auto&b:en)for(int k=1;;k++){string m;for(int i=0;i<k;i++)m+=body==0?'1':((i+body)&1?'2':'0');string w=a+m+b;int n=nodes(w);if(n>NM)break;if(bad0(w)||n<5)continue;if(F.count(w))continue;if(anyb(parmask(w)))F.insert(w);}
 size_t shape=F.size(),extra=0;
 map<pair<int,pair<int,int>>,int> dummy;
 for(int n=1;n<=M;n++){FILE*f=fopen((string(v[1])+to_string(n)).c_str(),"rb");if(!f){puts("no table");return 1;}U w;int A;while(fread(&w,8,1,f)==1){if(fread(&A,4,1,f)!=1)abort();vector<u32> r(A);if((int)fread(r.data(),4,A,f)!=A)abort();string s=str(w);int L=s.size();Tree g(s);int G=g.sz[(L-1)&1],H=n-G;bool same=L&1;Cls&t=R[same][G][H];if(!t.ex){t.ex=true;t.r.assign(A,~0ull>>(64-G));}
    U full=~0ull>>(64-G);bool hit=false;for(int p=0;p<A;p++){U miss=full&~(U)r[p],keep=0;if(L>1)for(;miss;miss&=miss-1){int q=__builtin_ctzll(miss);if(same&&p==q)continue;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);if(g.reason(d)==1){keep|=1ull<<q;hit=true;}}t.r[p]&=(U)r[p]|keep;}
    if(hit&&!F.count(s)){F.insert(s);extra++;}if(n<=12||hit||F.count(s))S[s]=r;}fclose(f);}
 for(auto&a:R)for(auto&b:a)for(auto&t:b)if(t.ex){int G=&t-&b[0];(void)G;}
 for(int sm=0;sm<2;sm++)for(int G=1;G<NX;G++)for(int H=0;H<NX;H++)if(R[sm][G][H].ex)setd(R[sm][G][H].r,R[sm][G][H].d,G);
 for(auto&w:F){string r(w.rbegin(),w.rend());if(!F.count(r)){printf("F not closed %s\n",w.c_str());return 1;}}
 Tn.resize(NX);{set<string> P;for(auto&w:F)for(size_t k=1;k<=w.size();k++)P.insert(w.substr(0,k));for(char l='0';l<'3';l++)P.insert(string(1,l));for(auto&w:P){Node x;x.w=w;Tree g(w);x.n=g.n;x.gl=g.sz[(w.size()-1)&1];x.go=g.n-x.gl;x.same=w.size()&1;tid[w]=T.size();Tn[x.n].push_back(T.size());T.push_back(x);}for(auto&x:T)for(int l=0;l<3;l++){auto it=tid.find(x.w+char('0'+l));if(it!=tid.end())x.to[l]=it->second;}}
 printf("family by shape %zu, more found in the tables %zu, prefixes %zu\n",shape,extra,T.size());
 // exact tables for the short nodes of T: read again
 for(int n=1;n<=M;n++){FILE*f=fopen((string(v[1])+to_string(n)).c_str(),"rb");U w;int A;while(fread(&w,8,1,f)==1){if(fread(&A,4,1,f)!=1)abort();vector<u32> r(A);if((int)fread(r.data(),4,A,f)!=A)abort();auto it=tid.find(str(w));if(it==tid.end())continue;Node&x=T[it->second];x.r.assign(r.begin(),r.end());setd(x.r,x.d,x.gl);}fclose(f);}
 auto show=[&](int n){printf("n=%d:",n);for(int sm=0;sm<2;sm++){printf(sm?" | same":" opp");for(int G=1;G<n;G++){int H=n-G;Cls&t=R[sm][G][H];if(!t.ex)continue;int w=0;for(int p=0;p<=min(K,(int)t.r.size()-1);p++){U m=t.r[p];if(sm)m|=1ull<<p;int q=G;while(q>0&&(m>>(q-1)&1))q--;w=max(w,q);}printf(" %d:%d",G,w);}}int nf=0;for(int sm=0;sm<2;sm++)for(int G=1;G<n;G++){Cls&t=R[sm][G][n-G];if(!t.ex)continue;U u=0;for(U z:t.r)u|=z;int m=G-__builtin_popcountll(u);nf+=m;if(m&&getenv("SHOWN")&&n<=atoi(getenv("SHOWN"))){printf("  [%d:G%d ",sm,G);for(int q=0;q<G;q++)if(!(u>>q&1))printf("%d,",q);printf("]");}}printf(" | far end alone: %d missing",nf);puts("");fflush(stdout);};
 for(int n=max(1,M-3);n<=M;n++)show(n);
 for(int n=M+1;n<=NM;n++){vector<array<int,2>> jobs;for(int sm=0;sm<2;sm++)for(int G=1;G<n&&G<=63;G++)jobs.push_back({sm,G});atomic<int> nx(0);
  auto work=[&]{typedef array<array<unsigned char,3>,2> C6;vector<vector<C6>> rc(NX,vector<C6>(NX));vector<char> tr(T.size());for(;;){int id=nx++;if(id>=(int)jobs.size())return;int sm=jobs[id][0],G=jobs[id][1],H=n-G;int A=sm?G:H;Cls out;
    auto step=[&](int g,int h,int s,int z){for(int l=0;l<3;l++){int nz=l?0:z+1;if(nz>2)continue;int g2=g+(s==0?1+(l==2):l>=1),h2=h+(s==1?1+(l==2):l>=1);if(g2>G||h2>H)continue;rc[g2][h2][s][nz]=1;}};
    auto clr=[&]{for(int a=0;a<=G;a++)for(int b=0;b<=H;b++)rc[a][b]=C6{};};
    clr();step(0,0,sm?0:1,0);for(int t=1;t<n;t++)for(int g=max(0,t-H);g<=min(t,G);g++)for(int s=0;s<2;s++)for(int k=0;k<3;k++)if(rc[g][t-g][s][k])step(g,t-g,1-s,k);
    {auto&z=rc[G][H][0];if(!(z[0]|z[1]|z[2]))continue;}
    out.ex=true;out.r.assign(A,0);
    for(int p=0;p<=(A-1)/2;p++)for(int q=0;q<G;q++){if(sm&&p==q)continue;
      // is a cut good? rx/dx = places/depths of z for x with first on p ; piece y read backwards
      auto good=[&](const vector<U>&Xr,const vector<U>&Xd,const vector<U>&Yr,int g,int h,int s){int U_=(s?G-g:H-h);int c=q-g;
         if(p<(int)Xd.size()&&c>=0&&c<(int)Yr.size()&&(Xd[p]&Yr[c]))return true;
         // y below, x above: first step on p - (nodes of y on that side), last step on q inside y ; places e of u and f of z with e + f = U_ - 1
         int Ay=sm?G-g:H-h;int p2=p-Ay;if(p2>=0&&p2<(int)Xr.size()&&q<(int)Yr.size()){U e=Yr[q];U f=Xr[p2];for(;e;e&=e-1){int k=U_-1-__builtin_ctzll(e);if(k>=0&&(f>>k&1))return true;}}return false;};
      auto cx=[&](int g,int h,int s)->Cls&{return s?R[s==(sm?0:1)][h][g]:R[s==(sm?0:1)][g][h];};
      auto cy=[&](int g,int h,int s)->Cls&{int g2=G-g,h2=H-h;return s?R[1][g2][h2]:R[0][h2][g2];}; // u on side 1-s
      // the rest y (a word of T read backwards) is fixed: does some later cut (this one included) work?  xn = node of T or -1
      auto rest=[&](int xn,int g,int h,int s,int yn)->bool{ // true = beaten
        const string&yr=T[yn].w;int k=yr.size();string yy=yr;int g0=g,h0=h,s0=s,x=xn;bool first=true;while(k>0){
          if(!(first&&g0+h0==0)){auto it=tid.find(yy.substr(0,k));const Node&Y=T[it->second];const vector<U>*Xr,*Xd;if(x>=0){Xr=&T[x].r;Xd=&T[x].d;}else{Cls&q1=cx(g0,h0,s0);Xr=&q1.r;Xd=&q1.d;}if(good(*Xr,*Xd,Y.r,g0,h0,s0))return true;}
          int l=yy[k-1]-'0';s0=(g0+h0==0&&first)?(sm?0:1):1-s0;g0+=s0==0?1+(l==2):l>=1;h0+=s0==1?1+(l==2):l>=1;if(first&&g+h==0){x=tid.at(string(1,char('0'+l)));}else if(x>=0)x=T[x].to[l];first=false;k--;}
        if(x>=0){Demand d;Tree t(T[x].w);d.add(t.sp[0],p);d.add(t.sp.back(),q);if(t.reason(d)==1)return true;}return false;};
      bool win=true;
      for(int yn:Tn[n]){const Node&Y=T[yn];if(Y.same!=(bool)sm)continue;Tree t(Y.w);if(t.sz[0]!=G)continue;if(!rest(-1,0,0,0,yn)){win=false;break;}}
      if(!win)continue;
      clr();fill(tr.begin(),tr.end(),0);
      auto tstep=[&](int xn,int g,int h,int s,int z){for(int l=0;l<3;l++){if(!l&&z>=2)continue;int to=xn<0?-1:T[xn].to[l];int g2=g+(s==0?1+(l==2):l>=1),h2=h+(s==1?1+(l==2):l>=1);if(g2>G||h2>H)continue;if(to>=0)tr[to]=1;else rc[g2][h2][s][l?0:z+1]=1;}};
      for(char l='0';l<'3';l++){int x=tid.at(string(1,l));int s=sm?0:1;int a=1+(l=='2'),b=l>='1';if((s?b:a)<=G&&(s?a:b)<=H)tr[x]=1;}
      for(int t=1;t<n&&win;t++){
        auto handle=[&](int xn,int g,int h,int s,int zmask){ // returns after steps
          const vector<U>*Xr,*Xd;if(xn>=0){Xr=&T[xn].r;Xd=&T[xn].d;}else{Cls&q1=cx(g,h,s);if(!q1.ex)return;Xr=&q1.r;Xd=&q1.d;}
          int us=1-s,uu=us?H-h:G-g;for(int yn:Tn[n-t]){const Node&Y=T[yn];if(Y.gl!=uu||Y.same!=(us==0))continue;if(Y.w.back()=='0'&&false)continue;if(!rest(xn,g,h,s,yn)){win=false;return;}}
          Cls&y=cy(g,h,s);if(!y.ex||good(*Xr,*Xd,y.r,g,h,s))return;for(int k=0;k<3;k++)if(zmask>>k&1)tstep(xn,g,h,1-s,k);};
        for(int xn:Tn[t])if(tr[xn]){const Node&X=T[xn];int s=((X.w.size()-1)&1)?(sm?1:0):(sm?0:1);int g=s?X.go:X.gl,h=t-g;int z=0;for(int i=X.w.size()-1;i>=0&&X.w[i]=='0';i--)z++;handle(xn,g,h,s,1<<min(z,2));if(!win)break;}
        for(int g=max(0,t-H);g<=min(t,G)&&win;g++)for(int s=0;s<2&&win;s++){auto&z=rc[g][t-g][s];int m=z[0]|z[1]<<1|z[2]<<2;if(m)handle(-1,g,t-g,s,m);}}
      if(win)out.r[p]|=1ull<<q;}
    for(int p=0;p<=(A-1)/2;p++){U m=rv(out.r[p],G);if(p==A-1-p)out.r[p]|=m;else out.r[A-1-p]=m;}
    setd(out.r,out.d,G);R[sm][G][H]=out;}};
  vector<thread> h;for(int k=0;k<4;k++)h.emplace_back(work);for(auto&x:h)x.join();
  if(getenv("LIFT")){ifstream in(string(getenv("LIFT"))+to_string(n)+".txt");string line;while(getline(in,line)){istringstream is(line);int a,G,H;is>>a>>G>>H;is>>hex;Cls&t=R[a][G][H];if(!t.ex)abort();U m;for(int p=0;is>>m;p++){int A=t.r.size();if(p>=A)break;if(a)m&=~(1ull<<p);t.r[p]|=m;t.r[A-1-p]|=rv(m,G);}setd(t.r,t.d,G);}}
  for(int xn:Tn[n]){Node&x=T[xn];vector<U> pm=parmask(x.w);x.r=R[x.same][x.gl][x.go].r;if(TAIL&&(TAIL==2||x.w.find("2020")!=string::npos||x.w.find("0202")!=string::npos)){int A=x.r.size(),G=x.gl;for(int p=0;p<A;p++)for(int q=0;q<G;q++)if((min(p,q)<=2||min(A-1-p,G-1-q)<=2)&&!(x.same&&p==q)&&!((p<4&&q<4)||(A-1-p<4&&G-1-q<4)))x.r[p]|=1ull<<q;}
   for(size_t p=0;p<x.r.size();p++)x.r[p]&=~pm[p];setd(x.r,x.d,x.gl);}
  show(n);}
 if(getenv("DUMPR")){FILE*f=fopen(getenv("DUMPR"),"w");for(int sm=0;sm<2;sm++)for(int G=1;G<NX;G++)for(int H=0;H<NX;H++){Cls&t=R[sm][G][H];if(!t.ex||G+H>NM)continue;fprintf(f,"C %d %d %d",sm,G,H);for(U x:t.r)fprintf(f," %llx",x);fprintf(f,"\n");}
  for(auto&x:T)if(x.n<=NM){fprintf(f,"T %s",x.w.c_str());for(U m:x.r)fprintf(f," %llx",m);fprintf(f,"\n");}fclose(f);}
}
