#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int t;cin>>t;while(t--){
  int n,m;cin>>n>>m;vector<int>p(n+1),sz(n+1,1);iota(p.begin(),p.end(),0);
  function<int(int)> root=[&](int x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;};
  for(int i=0;i<m;i++){int u,v;cin>>u>>v;u=root(u);v=root(v);if(u!=v){if(sz[u]<sz[v])swap(u,v);p[v]=u;sz[u]+=sz[v];}}
  vector<int> sizes;for(int i=1;i<=n;i++)if(p[i]==i&&sz[i]>1)sizes.push_back(sz[i]);
  sort(sizes.rbegin(),sizes.rend());long long answer=0,score=0;int treeEdges=0;
  for(long long s:sizes){answer+=score*(s-1)+s*(s+1)*(s-1)/3;score+=s*(s-1);treeEdges+=s-1;}
  answer+=1LL*(m-treeEdges)*score;cout<<answer<<'\n';
 }
}
