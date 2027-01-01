#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;cin>>n;
 vector<vector<int>>a(n,vector<int>(n)),f=a;
 vector<int>v(n);
 for(int i=0;i<n;i++){
 int h=0;
 for(int j=0;j<n;j++){
 cin>>a[i][j];
 h=a[i][j]?h+1:0;
 v[j]=a[i][j]?v[j]+1:0;
 f[i][j]=min(h,v[j]);
 }
 }
 fill(v.begin(),v.end(),0);
 int ans=0;
 for(int i=n-1;i>=0;i--){
 int h=0;
 for(int j=n-1;j>=0;j--){
 h=a[i][j]?h+1:0;
 v[j]=a[i][j]?v[j]+1:0;
 ans=max(ans,min(f[i][j],min(h,v[j])));
 }
 }
 cout<<max(0,4*ans-3);
 return 0;
}
