#include<bits/stdc++.h>
using namespace std;
int main(){
 string s;
 while(cin>>s){
 int n=s.size(),j=0;
 vector<long long>f(n+1);
 for(int i=0;i<n;i++){
 if(i&&s[i]!=s[i-1])j=i;
 long long l=i-j+1;
 f[i+1]=max({f[i],f[max(0,j-1)]+l*l,f[j]+(l-1)*(l-1)});
 }
 cout<<f[n]<<endl;
 }
 return 0;
}
