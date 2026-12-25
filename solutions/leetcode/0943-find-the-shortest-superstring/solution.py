class Solution:
    def shortestSuperstring(self, words):
        from functools import cache
        n = len(words)
        def extra(a,b):
            for k in range(min(len(a),len(b)),0,-1):
                if a.endswith(b[:k]):
                    return b[k:]
            return b
        add = [[extra(a,b) for b in words] for a in words]
        @cache
        def dp(mask,i):
            if not mask:
                return ''
            choices = []
            for j in range(n):
                if mask>>j&1:
                    choices.append(add[i][j]+dp(mask^(1<<j),j))
            return min(choices,key=len)
        allbits = (1<<n)-1
        return min((w+dp(allbits^(1<<i),i) for i,w in enumerate(words)),key=len)
