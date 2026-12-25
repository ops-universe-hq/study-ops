class Solution:
    def minimumTimeRequired(self, jobs, k):
        jobs.sort(reverse=True)
        load = [0]*k
        def dfs(i,limit):
            if i==len(jobs):
                return True
            tried = set()
            for j,v in enumerate(load):
                if v in tried or v+jobs[i]>limit:
                    continue
                tried.add(v)
                load[j] += jobs[i]
                ok = dfs(i+1,limit)
                load[j] -= jobs[i]
                if ok:
                    return True
            return False
        lo,hi = max(jobs),sum(jobs)
        while lo<hi:
            mid = (lo+hi)//2
            if dfs(0,mid):
                hi = mid
            else:
                lo = mid+1
        return lo
