class Solution:
    def longestPalindrome(self, words):
        from collections import Counter
        remaining = Counter()
        length = 0
        for word in words:
            rev = word[::-1]
            if remaining[rev]:
                remaining[rev] -= 1
                length += 4
            else:
                remaining[word] += 1
        if any(a==b and count for (a,b),count in remaining.items()):
            length += 2
        return length
