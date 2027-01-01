#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;
 while(cin>>n){
 vector<long long>a(n+2,1);
 for(int i=1;i<=n;i++)cin>>a[i];
 vector<vector<long long>>f(n+2,vector<long long>(n+2));
 for(int i=n;i>=0;i--)for(int j=i+2;j<=n+1;j++)
 for(int k=i+1;k<j;k++)
 f[i][j]=max(f[i][j],f[i][k]+f[k][j]+a[i]*a[k]*a[j]);
 cout<<f[0][n+1]<<endl;
 }
 return 0;
}
