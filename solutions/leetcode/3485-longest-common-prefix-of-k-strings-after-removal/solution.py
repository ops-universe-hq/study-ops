class Solution:
    def longestCommonPrefix(self, words, k):
        n = len(words)
        if k>=n:
            return [0]*n
        order = sorted(range(n),key=words.__getitem__)
        def lcp(i,j):
            a,b = words[order[i]],words[order[j]]
            t = 0
            while t<min(len(a),len(b)) and a[t]==b[t]:
                t += 1
            return t
        lengths = [lcp(i,i+k-1) for i in range(n-k+1)]
        best = max(lcp(i,i+k) for i in range(n-k))
        ans = [best]*n
        left = right = 0
        for i in range(n):
            if i>=k:
                left = max(left,lengths[i-k])
            if i>=k:
                right = max(right,lengths[n-i])
            ans[order[i]] = max(ans[order[i]],left)
            ans[order[n-1-i]] = max(ans[order[n-1-i]],right)
        return ans
