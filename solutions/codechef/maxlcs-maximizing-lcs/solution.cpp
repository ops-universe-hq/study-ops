class Solution {
public:
 int longestPalindromeSubsequenceHalf(const string &s){
 int n=s.size();
 vector<int>f(n);
 for(int i=n-1;i>=0;--i){
 int prev=0;
 for(int j=i+1;j<n;++j){
 int old=f[j];
 f[j]=s[i]==s[j]?prev+1:max(f[j],f[j-1]);
 prev=old;
 }
 }
 return f[n-1];
 }
};
