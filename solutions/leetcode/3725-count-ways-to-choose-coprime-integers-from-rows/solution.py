class Solution:
    def countCoprime(self,mat):
        mod=10**9+7
        ways=[1]*151
        for row in mat:
            a=Counter(row)
            for i in range(1,151):
                ways[i]=ways[i]*sum(a[j] for j in range(i,151,i))%mod
        for i in range(150,0,-1):
            ways[i]=(ways[i]-sum(ways[2*i::i]))%mod
        return ways[1]
