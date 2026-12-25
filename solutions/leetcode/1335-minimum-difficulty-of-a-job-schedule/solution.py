class Solution:
    def minDifficulty(self, jobDifficulty: list[int], d: int) -> int:
        n=len(jobDifficulty)
        if n<d:return -1
        inf=10**9; prev=[inf]*(n+1);prev[0]=0
        for day in range(1,d+1):
            cur=[inf]*(n+1)
            for j in range(day,n+1):
                peak=0
                for k in range(j-1,day-2,-1):
                    peak=max(peak,jobDifficulty[k]);cur[j]=min(cur[j],prev[k]+peak)
            prev=cur
        return prev[n]
