#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n,m;cin>>n>>m;vector<vector<pair<int,int>>> adj(n+1);
 for(int i=0;i<m;i++){int u,v,w;cin>>u>>v>>w;int r=w%10;adj[u].push_back({v,r});adj[v].push_back({u,(10-r)%10});}
 vector<int> potential(n+1,-1);long long ans[10]={};
 for(int root=1;root<=n;root++)if(potential[root]<0){
  vector<int> nodes;nodes.push_back(root);potential[root]=0;
  for(size_t i=0;i<nodes.size();i++){int u=nodes[i];for(auto edge:adj[u]){int v=edge.first,expected=(potential[u]+edge.second)%10;if(potential[v]<0){potential[v]=expected;nodes.push_back(v);}}}
  int g=10;for(int u:nodes)for(auto edge:adj[u]){int discrepancy=(potential[u]+edge.second-potential[edge.first]+10)%10;g=__gcd(g,discrepancy);}
  long long count[10]={};for(int u:nodes)count[potential[u]%g]++;
  for(int d=0;d<10;d++){long long total=0;for(int r=0;r<g;r++)total+=count[r]*count[(r+d)%g];if(d%g==0)total-=nodes.size();ans[d]+=total;}
 }
 for(long long x:ans)cout<<x<<'\n';
}
