#include<bits/stdc++.h>
using namespace std;
int main(){
 int A=17;
 cout<<"The 3rd bit is "<<((A&8)?"set":"unset")<<endl;
 cout<<"The 0th bit is "<<((A&1)?"set":"unset")<<endl;
 cout<<"After setting the 0th bit in A: "<<(A|1)<<endl;
 cout<<"After flipping the 3rd bit in A: "<<(A^8)<<endl;
 return 0;
}
