class Solution:
    def maxProfitAssignment(self,difficulty,profit,worker):
        jobs=sorted(zip(difficulty,profit))
        ans=best=i=0
        for x in sorted(worker):
            while i<len(jobs) and jobs[i][0]<=x:
                best=max(best,jobs[i][1])
                i+=1
            ans+=best
        return ans
