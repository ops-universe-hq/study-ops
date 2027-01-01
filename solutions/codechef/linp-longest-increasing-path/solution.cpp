#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,m;
 while(cin>>n>>m){
 vector<vector<int>>a(n,vector<int>(m)),f=a;
 vector<pair<int,int>>v;
 for(int i=0;i<n;i++)for(int j=0;j<m;j++){
 cin>>a[i][j];v.push_back({i,j});
 }
 sort(v.begin(),v.end(),[&](auto x,auto y){
 return a[x.first][x.second]<a[y.first][y.second];
 });
 int ans=0;
 for(auto [i,j]:v){
 int k=a[i][j],z=0;
 for(int t:{-1,1}){
 if(i+t>=0&&i+t<n&&a[i+t][j]<k)z=max(z,f[i+t][j]);
 if(j+t>=0&&j+t<m&&a[i][j+t]<k)z=max(z,f[i][j+t]);
 }
 f[i][j]=z+1;ans=max(ans,z+1);
 }
 cout<<ans<<endl;
 }
 return 0;
}
