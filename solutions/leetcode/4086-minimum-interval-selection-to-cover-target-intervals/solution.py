class Solution:
    def minSelection(self,availableIntervals,targetIntervals):
        a=sorted(availableIntervals)
        end=-inf
        i=ans=0
        for l,r in sorted(targetIntervals):
            while end<r:
                start=max(end,l)
                far=end
                while i<len(a) and a[i][0]<=start:
                    far=max(far,a[i][1])
                    i+=1
                if far<start or far==end: return -1
                end=far
                ans+=1
        return ans
