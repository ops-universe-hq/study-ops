#include<bits/stdc++.h>
using namespace std;
int main(){
 string s;cin>>s;
 int n=s.size();
 const long long M=1000000007;
 vector<long long>f(n);
 for(int i=n-1;i>=0;i--){
 long long prev=0;f[i]=1;
 for(int j=i+1;j<n;j++){
 long long old=f[j];
 f[j]=(old+f[j-1]+(s[i]==s[j]?1:-prev)+M)%M;
 prev=old;
 }
 }
 cout<<f[n-1];
 return 0;
}
