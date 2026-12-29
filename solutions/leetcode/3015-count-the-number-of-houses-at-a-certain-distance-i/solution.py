class Solution:
    def countOfPairs(self, n, x, y):
        ans = [0]*n
        for i in range(1,n):
            for j in range(i+1,n+1):
                d = min(j-i,abs(i-x)+1+abs(j-y),abs(i-y)+1+abs(j-x))
                ans[d-1] += 2
        return ans
