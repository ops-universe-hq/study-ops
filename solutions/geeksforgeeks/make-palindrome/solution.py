class Solution:
    def makePalindrome(self, arr):
        from collections import Counter
        counts = Counter(arr)
        odd = 0
        for s,n in counts.items():
            if s==s[::-1]:
                odd += n%2
            elif counts[s[::-1]] != n:
                return False
        return odd<=1
