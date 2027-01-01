#include<bits/stdc++.h>
using namespace std;
int main(){
 vector<int>f(10001);
 for(int i=1;i<=10000;i++){
 int k=32-__builtin_clz(i),p=1<<k;
 if(i==p-1){f[i]=k;continue;}
 f[i]=k+1+f[p-1-i];
 for(int j=0;j<k-1;j++)
 f[i]=min(f[i],k+1+j+f[i-p/2+(1<<j)]);
 }
 int n;while(cin>>n)cout<<f[n]<<endl;
 return 0;
}
