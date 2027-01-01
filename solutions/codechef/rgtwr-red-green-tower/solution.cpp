#include<bits/stdc++.h>
using namespace std;
int main(){
 int r,g;
 const int m=1000000007;
 while(cin>>r>>g){
 if(r>g)swap(r,g);
 vector<int>f(r+1);f[0]=1;
 int total=0;
 for(int i=1;total+i<=r+g;i++){
 total+=i;
 for(int j=min(r,total);j>=i;--j)
 if((f[j]+=f[j-i])>=m)f[j]-=m;
 }
 long long ans=0;
 for(int i=max(0,total-g);i<=r;i++)ans+=f[i];
 cout<<ans%m<<endl;
 }
 return 0;
}
