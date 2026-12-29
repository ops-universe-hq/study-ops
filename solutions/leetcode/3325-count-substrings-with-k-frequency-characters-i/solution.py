class Solution:
    def numberOfSubstrings(self, s, k):
        from collections import Counter
        freq = Counter()
        left = ans = 0
        for c in s:
            freq[c] += 1
            while freq[c]>=k:
                freq[s[left]] -= 1
                left += 1
            ans += left
        return ans
