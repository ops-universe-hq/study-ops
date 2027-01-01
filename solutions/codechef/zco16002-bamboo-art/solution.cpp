#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;cin>>n;
 vector<int>a(n),idx(100001,-1);
 for(int&x:a)cin>>x;
 sort(a.begin(),a.end());
 vector<vector<short>>f(n,vector<short>(n,2));
 int ans=1;
 for(int j=0;j<n;j++){
 for(int i=0;i<j;i++){
 int v=2*a[i]-a[j];
 if(v>=0&&idx[v]>=0)f[i][j]=1+f[idx[v]][i];
 ans=max(ans,(int)f[i][j]);
 }
 idx[a[j]]=j;
 }
 cout<<ans;
 return 0;
}
