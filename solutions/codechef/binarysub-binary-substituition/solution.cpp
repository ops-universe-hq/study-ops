class Solution {
public:
 int countWays(const string &s) {
 int a=1,b=1;
 for(int i=1;i<s.size();++i){
 int c=(b+(s[i]==s[i-1]?0:a))%998244353;
 a=b;b=c;
 }
 return b;
 }
};
