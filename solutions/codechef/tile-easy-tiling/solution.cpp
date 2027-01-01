#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 long long n;cin>>n;
 long long x=0,y=1,m=1000000007;
 for(int i=40;i>=0;i--){
 long long p=x*((2*y-x+m)%m)%m;
 long long q=(x*x+y*y)%m;
 if((n>>i)&1){x=q;y=(p+q)%m;}
 else{x=p;y=q;}
 }
 cout<<y<<endl;
 }
 return 0;
}
