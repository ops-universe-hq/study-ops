class Solution:
    def minSwapsCouples(self, row):
        pos = {x:i for i,x in enumerate(row)}
        ans = 0
        for i in range(0,len(row),2):
            p = row[i]^1
            if row[i+1]!=p:
                j = pos[p]
                x = row[i+1]
                row[i+1],row[j] = p,x
                pos[x] = j
                ans += 1
        return ans
