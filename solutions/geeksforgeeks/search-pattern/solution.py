class Solution:
    def search(self, pat, txt):
        n, m = len(txt), len(pat)
        if m > n:
            return []
        lps = [0] * m
        j = 0
        for i in range(1, m):
            while j and pat[i] != pat[j]:
                j = lps[j - 1]
            if pat[i] == pat[j]:
                j += 1
                lps[i] = j
        ans = []
        i = j = 0
        while i < n:
            if txt[i] == pat[j]:
                i += 1
                j += 1
                if j == m:
                    ans.append(i - m)
                    j = lps[j - 1]
            elif j:
                j = lps[j - 1]
            else:
                i += 1
        return ans
