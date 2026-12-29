#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n,k;cin>>n>>k;
 vector<vector<int>> children(n+1);vector<int> parent(n+1);
 for(int i=0;i<n-1;i++){int a,b;cin>>a>>b;children[a].push_back(b);parent[b]=a;}
 vector<int> bit(n+1);
 auto add=[&](int p,int v){for(;p<=n;p+=p&-p)bit[p]+=v;};
 auto sum=[&](int p){int z=0;for(;p>0;p-=p&-p)z+=bit[p];return z;};
 long long ans=0;
 vector<pair<int,bool>> stack;
 for(int root=1;root<=n;root++)if(!parent[root])stack.push_back({root,false});
 while(!stack.empty()){
  auto [v,done]=stack.back();stack.pop_back();
  if(done){add(v,-1);continue;}
  ans+=sum(min(n,v+k))-sum(max(0,v-k-1));
  add(v,1);stack.push_back({v,true});
  for(int u:children[v])stack.push_back({u,false});
 }
 cout<<ans<<'\n';
}
