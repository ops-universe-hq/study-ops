#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;cin>>n;
 bitset<10>z;
 while(n--){bitset<10>x;cin>>x;z^=x;}
 cout<<z.to_ulong()<<endl;
 return 0;
}
