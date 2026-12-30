class Solution:
    def largestPower(self,nums):
        groups=[nums]
        ans=[]
        for bit in range(14,-1,-1):
            mask=1<<bit
            total=0
            for i,g in enumerate(groups):
                a=[x for x in g if x&mask]
                total+=len(a)
                if len(a)<len(g):
                    if a: groups[i:i+1]=[a,[x for x in g if not x&mask]]
                    break
            ans.append(total)
        return ans
