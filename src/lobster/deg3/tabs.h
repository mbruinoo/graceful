// shared by brute.cpp and step.cpp: block table, exact pair tables, kept states
#pragma once
#include "common.h"
const int J=12;inline const bool R000=getenv("BARE")!=0;inline int KW=14; // KW: block size of the table
 typedef array<u64,J*J> Ent; 
struct Tabs{ vector<array<int,3>> W; unordered_map<u64,int> wid; vector<int> wn; vector<string> ws; vector<int> at; vector<Ent> R; int N=0;
 static u64 code(const string&w){u64 z=1;for(char c:w)z=z<<2|(c-'0');return z;}
 void states(const char*fn){ifstream f(fn);string l;while(getline(f,l)){int s,a,b;if(sscanf(l.c_str(),"W s%d (%d,%d)",&s,&a,&b)==3&&!(s==0&&a==b))W.push_back({s,a,b});}}
 int id(const string&w){auto it=wid.find(code(w));return it==wid.end()?-1:it->second;}
 void load(const char*fn){ vector<vector<string>> Q(KW);Q[0]={""};for(int n=1;n<KW;n++)for(int l=0;l<(getenv("LET")?atoi(getenv("LET"))+1:4);l++)if(n>l)for(auto&w:Q[n-1-l]){string u=w+char('0'+l);if(R000||u.find("000")==string::npos)Q[n].push_back(u);} for(int n=1;n<KW;n++)for(auto&w:Q[n]){wid[code(w)]=ws.size();ws.push_back(w);wn.push_back(n);} N=ws.size(); at.assign((size_t)N*N,-1); FILE*f=fopen(fn,"rb");int a;char b[32];while((a=fgetc(f))!=EOF){ if(fread(b,1,a,f)!=(size_t)a)abort();string x(b,a);a=fgetc(f);if(fread(b,1,a,f)!=(size_t)a)abort();string y(b,a);int s=fgetc(f);Ent e;if(fread(e.data(),8,J*J,f)!=J*J)abort();int k=at[(size_t)id(x)*N+id(y)];if(k<0){k=R.size();R.resize(k+2);at[(size_t)id(x)*N+id(y)]=k;}R[k+s]=e;}fclose(f);}
 const u64* get(int x,int y,int s){int k=at[(size_t)x*N+y];return k<0?0:R[k+s].data();}
 unordered_map<u64,u64> cm; // exact: word -> which states it closes
 void exact(const string&dir,int n1,int n2){ cm.reserve(3000000); for(int n=n1;n<=n2;n++){ifstream f(dir+"/L"+to_string(n),ios::binary);u64 w;int A;vector<unsigned> r;while(f.read((char*)&w,8)){f.read((char*)&A,4);r.resize(A);f.read((char*)r.data(),4*A);int L=(63-__builtin_clzll(w))/2,sd=(L-1)&1;u64 m=0;for(size_t i=0;i<W.size();i++)if(W[i][0]==sd){int a=W[i][1],b=W[i][2];if((a>0&&a-1<A&&(r[a-1]>>b&1))||(b>0&&a<A&&(r[a]>>(b-1)&1)))m|=1ull<<i;}cm[w]=m;}}}
 static bool valid(const Tree&T,int p,int q){int g=T.side[T.sp.back()];return p>=0&&q>=0&&p<T.S[0]&&q<T.S[g]&&!(g==0&&p==q);}
 u64 open(const string&M){ // states not excluded by parity for M
  Tree T(M);int sd=(M.size()-1)&1;u64 m=0;for(size_t i=0;i<W.size();i++)if(W[i][0]==sd){int a=W[i][1],b=W[i][2];if((valid(T,a-1,b)&&!excluded(T,a-1,b))||(valid(T,a,b-1)&&!excluded(T,a,b-1)))m|=1ull<<i;}return m;} };
