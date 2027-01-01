class Solution{
public:
 int maximumChocolates(int n,int m,vector<vector<int>>& a){
 vector<vector<int>>f(m,vector<int>(m));
 for(int i=n-1;i>=0;i--){
 auto g=f;
 for(int j=0;j<m;j++)for(int k=0;k<m;k++){
 int v=f[j][k];
 for(int x=max(0,j-1);x<=min(m-1,j+1);x++)
 for(int y=max(0,k-1);y<=min(m-1,k+1);y++)
 v=max(v,f[x][y]);
 g[j][k]=v+a[i][j]+(j==k?0:a[i][k]);
 }
 f.swap(g);
 }
 return f[0][m-1];
 }
};
