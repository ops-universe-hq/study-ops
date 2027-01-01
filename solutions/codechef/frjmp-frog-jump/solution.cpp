#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;
 while(cin>>n){
 vector<int>a(n);
 for(int&x:a)cin>>x;
 vector<vector<char>>f(n,vector<char>(n+2));
 f[0][0]=1;
 bool ok=false;
 for(int i=1;i<n;i++)for(int j=i-1;j>=0;j--){
 int k=a[i]-a[j];if(k>i)break;
 if(f[j][k-1]||f[j][k]||f[j][k+1]){
 f[i][k]=1;if(i==n-1)ok=true;
 }
 }
 cout<<(ok?"true":"false")<<endl;
 }
 return 0;
}
