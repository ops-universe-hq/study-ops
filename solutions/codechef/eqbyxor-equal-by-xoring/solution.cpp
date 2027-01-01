#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int a,b,n;cin>>a>>b>>n;
 int z=a^b;
 long long p=1;
 while(p<n)p*=2;
 cout<<(!z?0:z<n?1:z<p?2:-1)<<'\n';
 }
 return 0;
}
