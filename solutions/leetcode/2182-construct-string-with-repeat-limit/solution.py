class Solution:
    def repeatLimitedString(self, s, repeatLimit):
        from collections import Counter
        counts = Counter(s)
        letters = sorted(counts)
        result = []
        while letters:
            c = letters[-1]
            take = min(counts[c],repeatLimit)
            result.append(c*take)
            counts[c] -= take
            if not counts[c]:
                letters.pop()
            elif len(letters)==1:
                break
            else:
                d = letters[-2]
                result.append(d)
                counts[d] -= 1
                if not counts[d]:
                    letters.pop(-2)
        return ''.join(result)
