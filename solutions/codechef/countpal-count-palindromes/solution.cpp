class Solution {
public:
 long long countWays(string s) {
 int n=s.size();
 vector<int>f(n+1);
 vector<vector<bool>>p(n,vector<bool>(n));
 f[0]=1;
 for(int j=0;j<n;j++)
 for(int i=0;i<=j;i++)
 if(s[i]==s[j]&&(j-i<2||p[i+1][j-1])){
 p[i][j]=true;
 f[j+1]=(f[j+1]+f[i])%1000000007;
 }
 return f[n];
 }
};
