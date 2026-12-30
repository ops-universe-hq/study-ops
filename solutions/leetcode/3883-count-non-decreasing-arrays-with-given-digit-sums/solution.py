class Solution:
    def countArrays(self,digitSum):
        groups=defaultdict(list)
        for x in range(5001): groups[sum(map(int,str(x)))].append(x)
        dp=[(0,1)]
        for d in digitSum:
            nxt=[]
            j=s=0
            for x in groups[d]:
                while j<len(dp) and dp[j][0]<=x:
                    s+=dp[j][1]
                    j+=1
                nxt.append((x,s%1000000007))
            dp=nxt
        return sum(v for x,v in dp)%1000000007
