class Solution:
    def calcDiff(self, s):
        score = 0
        for word in s.lower().split():
            v = run = longest = 0
            for c in word:
                if c in 'aeiou':
                    v += 1
                    run = 0
                else:
                    run += 1
                    longest = max(longest,run)
            score += 5 if longest>=4 or 2*v<len(word) else 3
        return score
