class Solution:
    def minMoves(self, balance):
        if sum(balance)<0:
            return -1
        n = len(balance)
        for i,x in enumerate(balance):
            if x<0:
                need = -x
                ans = 0
                for d in range(1,n//2+1):
                    take = min(need,balance[i-d]+balance[(i+d)%n])
                    ans += d*take
                    need -= take
                    if not need:
                        return ans
        return 0
