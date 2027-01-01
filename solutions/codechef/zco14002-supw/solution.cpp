#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;cin>>n;
 long long a=0,b=0,c=0;
 while(n--){
 int x;cin>>x;
 long long t=min(a,min(b,c))+x;
 a=b;b=c;c=t;
 }
 cout<<min(a,min(b,c))<<endl;
 return 0;
}
