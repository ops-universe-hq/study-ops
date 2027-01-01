#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n,k;cin>>n>>k;
 long long a=1,b=0;
 while(n--){
 long long c=(a*k+b*(k-1))%1000000007;
 a=b;b=c;
 }
 cout<<a<<endl;
 }
 return 0;
}
