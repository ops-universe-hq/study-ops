class Solution:
    def beautifulIndices(self, s, a, b, k):
        from bisect import bisect_left
        pos = [i for i in range(len(s)) if s.startswith(b,i)]
        ans = []
        for i in range(len(s)):
            if s.startswith(a,i):
                j = bisect_left(pos,i-k)
                if j<len(pos) and pos[j]<=i+k:
                    ans.append(i)
        return ans
