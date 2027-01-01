#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n;cin>>n;
 vector<string>a(n);
 for(auto&x:a)cin>>x;
 vector<vector<int>>f(n,vector<int>(n+2));
 int ans=0;
 for(int j=n-1;j>=0;j--)
 for(int i=0;i<n;i++){
 int v=0;
 for(int u:{-2,-1,1,2})
 if(i+u>=0&&i+u<n)
 v=max(v,f[i+u][j+3-abs(u)]);
 f[i][j]=v+(a[i][j]=='P');
 if(a[i][j]=='K')ans=v;
 }
 cout<<ans<<endl;
 }
 return 0;
}
