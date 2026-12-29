class Solution:
    def minimumCost(self, target, words, costs):
        from collections import deque
        go = [{}]
        fail = [0]
        output = [0]
        value = [None]
        for w,c in zip(words,costs):
            i = 0
            for x in w:
                if x not in go[i]:
                    go[i][x] = len(go)
                    go.append({})
                    fail.append(0)
                    output.append(0)
                    value.append(None)
                i = go[i][x]
            if not value[i] or c<value[i][1]:
                value[i] = (len(w),c)
        q = deque(go[0].values())
        while q:
            i = q.popleft()
            for x,j in go[i].items():
                f = fail[i]
                while f and x not in go[f]:
                    f = fail[f]
                f = go[f].get(x,0)
                fail[j] = f
                output[j] = f if value[f] else output[f]
                q.append(j)
        dp = [0]+[10**15]*len(target)
        i = 0
        for k,x in enumerate(target,1):
            while i and x not in go[i]:
                i = fail[i]
            i = go[i].get(x,0)
            j = i if value[i] else output[i]
            while j:
                length,c = value[j]
                dp[k] = min(dp[k],dp[k-length]+c)
                j = output[j]
        return dp[-1] if dp[-1]<10**15 else -1
