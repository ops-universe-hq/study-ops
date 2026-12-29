#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n;cin>>n;vector<vector<int>> masks;int trivial=0;
 for(int i=0;i<n;i++){unsigned long long x;cin>>x;vector<int>b;for(int j=0;j<64;j++)if((x>>j)&1ULL)b.push_back(j);if(b.size()<2)trivial++;else masks.push_back(b);}
 int p[64],sz[64];for(int i=0;i<64;i++){p[i]=i;sz[i]=1;}
 struct Change{int child,parent,oldSize;};vector<Change> history;
 auto root=[&](int x){while(p[x]!=x)x=p[x];return x;};
 int components=64;
 auto unite=[&](int a,int b){a=root(a);b=root(b);if(a==b)return;if(sz[a]<sz[b])swap(a,b);history.push_back({b,a,sz[a]});p[b]=a;sz[a]+=sz[b];components--;};
 long long total=0;
 function<void(int)> dfs=[&](int i){
  if(i==(int)masks.size()){total+=components;return;}
  dfs(i+1);size_t checkpoint=history.size();
  const auto &bits=masks[i];for(size_t j=1;j<bits.size();j++)unite(bits[0],bits[j]);
  dfs(i+1);
  while(history.size()>checkpoint){auto c=history.back();history.pop_back();p[c.child]=c.child;sz[c.parent]=c.oldSize;components++;}
 };
 dfs(0);cout<<(total<<trivial)<<'\n';
}
