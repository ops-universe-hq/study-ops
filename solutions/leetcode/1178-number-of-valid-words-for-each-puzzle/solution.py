class Solution:
    def findNumOfValidWords(self, words, puzzles):
        from collections import Counter
        def mask(s):
            return sum(1<<(ord(c)-97) for c in set(s))
        counts = Counter(mask(w) for w in words)
        ans = []
        for p in puzzles:
            first = mask(p[0])
            rest = mask(p[1:])
            s = rest
            total = counts[first]
            while s:
                total += counts[s|first]
                s = (s-1)&rest
            ans.append(total)
        return ans
