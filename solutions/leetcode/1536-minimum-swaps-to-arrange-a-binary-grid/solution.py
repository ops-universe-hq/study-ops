class Solution:
    def minSwaps(self,grid):
        n=len(grid)
        zeros=[]
        for row in grid:
            z=0
            for x in reversed(row):
                if x: break
                z+=1
            zeros.append(z)
        ans=0
        for need in reversed(range(n)):
            for i,v in enumerate(zeros):
                if v>=need:
                    ans+=i
                    zeros.pop(i)
                    break
            else: return -1
        return ans
