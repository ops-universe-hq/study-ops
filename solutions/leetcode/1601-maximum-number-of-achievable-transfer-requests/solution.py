class Solution:
    def maximumRequests(self, n, requests):
        balance = [0]*n
        best = 0
        def dfs(i,t):
            nonlocal best
            if t+len(requests)-i<=best:
                return
            if i==len(requests):
                if not any(balance):
                    best = t
                return
            a,b = requests[i]
            balance[a] -= 1
            balance[b] += 1
            dfs(i+1,t+1)
            balance[a] += 1
            balance[b] -= 1
            dfs(i+1,t)
        dfs(0,0)
        return best
