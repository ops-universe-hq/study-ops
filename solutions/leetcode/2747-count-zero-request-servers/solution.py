class Solution:
    def countServers(self, n, logs, x, queries):
        logs.sort(key=lambda row:row[1])
        counts = {}
        left = right = 0
        ans = [0]*len(queries)
        for i in sorted(range(len(queries)),key=queries.__getitem__):
            t = queries[i]
            while right<len(logs) and logs[right][1]<=t:
                server = logs[right][0]
                counts[server] = counts.get(server,0)+1
                right += 1
            while left<right and logs[left][1]<t-x:
                server = logs[left][0]
                counts[server] -= 1
                if counts[server]==0:
                    del counts[server]
                left += 1
            ans[i] = n-len(counts)
        return ans
