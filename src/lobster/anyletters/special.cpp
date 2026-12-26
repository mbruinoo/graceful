// Words that need a larger block because of parity.  stdin: lines "word p q ..." ; for each: a block of 17..B nodes (x | y reversed), rest of >= 19 nodes, into a state one of whose closing pairs is in T and
// is not excluded by parity for the rest.  Blocks found earlier are tried first; prints the list "x|y|s p q a b : places" (format of extra.txt) to argv[2].   usage: special B out < lines
#include "common.h"
#include "small_solver.h"
bool inT(int p,int q){return min(p,q)<=4&&!(min(p,q)==0&&max(p,q)<=4);}
struct Z{string x,y;int s,p,q,a,b;vector<int> pl;};
int main(int c,char**v){int B=atoi(v[1]);mt19937 g(3);vector<Z> z;string l;int no=0,tot=0;map<string,int> use;while(getline(cin,l)){istringstream i(l);string M;int p,q;if(!(i>>M>>p>>q))continue;tot++;int L=M.size(),n=nodes(M),s=(L-1)&1;string R(M.rbegin(),M.rend());
  auto ok=[&](const string&x,const string&y,int a,int b){if(n-nodes(x)-nodes(y)<19)return false;string r=M.substr(x.size(),L-x.size()-y.size());Tree X(r);int s2=(r.size()-1)&1;auto f=[&](int P,int Q){return P>=0&&Q>=0&&inT(P,Q)&&P<X.S[0]&&Q<X.S[s2]&&!(s2==0&&P==Q)&&!excluded(X,P,Q);};return f(a-1,b)||f(a,b-1);};
  bool done=false;for(size_t k=0;k<z.size()&&!done;k++)if(z[k].p==p&&z[k].q==q&&z[k].s==s&&M.compare(0,z[k].x.size(),z[k].x)==0&&R.compare(0,z[k].y.size(),z[k].y)==0&&ok(z[k].x,z[k].y,z[k].a,z[k].b))done=true;
  for(int k=17;k<=B&&!done;k++)for(int i=1;i<L&&!done;i++)for(int j=1;i+j<L&&!done;j++){string x=M.substr(0,i),y=R.substr(0,j);if(nodes(x)+nodes(y)!=k||n-k<19)continue;int s2=(s+i+j)&1;for(int a=0;a<9&&!done;a++)for(int b=0;b<9&&!done;b++){if((s2==0&&a==b)||!ok(x,y,a,b))continue;Two F(x,y,s,g);if(F.run(p,q,a,b,4000,4)){z.push_back({x,y,s,p,q,a,b,F.pl});done=true;}}}
  if(!done){no++;printf("NONE %s\n",l.c_str());}}
 FILE*f=fopen(v[2],"w");for(auto&k:z){fprintf(f,"%s|%s|%d %d %d %d %d :",k.x.c_str(),k.y.c_str(),k.s,k.p,k.q,k.a,k.b);for(int w:k.pl)fprintf(f," %d",w);fprintf(f,"\n");}fclose(f);printf("lines %d, blocks used %zu, without one %d\n",tot,z.size(),no);}
