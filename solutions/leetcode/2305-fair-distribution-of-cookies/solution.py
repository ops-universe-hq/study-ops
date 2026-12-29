class Solution:
    def distributeCookies(self, cookies, k):
        cookies.sort(reverse=True)
        loads = [0]*k
        best = sum(cookies)
        def dfs(i):
            nonlocal best
            if i==len(cookies):
                best = min(best,max(loads))
                return
            seen = set()
            for j,v in enumerate(loads):
                if v in seen or v+cookies[i]>=best:
                    continue
                seen.add(v)
                loads[j] += cookies[i]
                dfs(i+1)
                loads[j] -= cookies[i]
        dfs(0)
        return best
