class Solution:
    def allPalindromes(self, s):
        from collections import Counter
        freq = Counter(s)
        mid = ''.join(x for x in freq if freq[x]%2)
        if len(mid)>1:
            return []
        chars = sorted(freq)
        out = []
        def dfs(t):
            if len(t)==len(s)//2:
                out.append(t+mid+t[::-1])
                return
            for x in chars:
                if freq[x]>=2:
                    freq[x] -= 2
                    dfs(t+x)
                    freq[x] += 2
        dfs('')
        return out
