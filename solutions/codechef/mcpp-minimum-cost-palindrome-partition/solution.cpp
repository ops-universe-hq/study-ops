#include<bits/stdc++.h>
using namespace std;
int main(){
 string s;int k;
 while(cin>>s>>k){
 int n=s.size(),p[105][105]={};
 for(int i=n-1;i>=0;--i)for(int j=i+1;j<n;j++)
 p[i][j]=p[i+1][j-1]+(s[i]!=s[j]);
 vector<int>f(n+1,999);f[0]=0;
 while(k--){
 vector<int>g(n+1,999);
 for(int j=1;j<=n;j++)
 for(int i=0;i<j;i++)g[j]=min(g[j],f[i]+p[i][j-1]);
 f.swap(g);
 }
 cout<<f[n]<<endl;
 }
 return 0;
}
