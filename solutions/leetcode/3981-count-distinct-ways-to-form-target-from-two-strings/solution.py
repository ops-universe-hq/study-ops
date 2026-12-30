class Solution:
    def interleaveCharacters(self,word1,word2,target):
        mod=1000000007
        n,m=len(word1),len(word2)
        dp=[[0]*(m+1) for _ in range(n+1)]
        dp[0][0]=1
        for c in target:
            nxt=[[0]*(m+1) for _ in range(n+1)]
            col=[0]*(m+1)
            for i in range(n+1):
                row=0
                for j in range(m+1):
                    a=col[j] if i and word1[i-1]==c else 0
                    b=row if j and word2[j-1]==c else 0
                    nxt[i][j]=(a+b)%mod
                    row+=dp[i][j]
                    col[j]+=dp[i][j]
            dp=nxt
        return sum(sum(row[1:]) for row in dp[1:])%mod
