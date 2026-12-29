class Solution:
    def maxPalindromesAfterOperations(self, words):
        from collections import Counter
        pairs = sum(v//2 for v in Counter(''.join(words)).values())
        ans = 0
        for size in sorted(map(len,words)):
            pairs -= size//2
            if pairs<0:
                break
            ans += 1
        return ans
