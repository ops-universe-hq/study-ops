#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;cin>>n;
 vector<int>a(n),f(n+1,n);
 for(auto&x:a)cin>>x;
 f[0]=0;
 bool p[301][301]={};
 for(int j=0;j<n;j++)
 for(int i=0;i<=j;i++){
 p[i][j]=a[i]==a[j]&&(j-i<2||p[i+1][j-1]);
 if(p[i][j])f[j+1]=min(f[j+1],f[i]+1);
 }
 cout<<f[n]<<endl;
 return 0;
}
