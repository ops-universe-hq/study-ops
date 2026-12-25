class Solution:
    def editDistance(self, s1, s2):
        if len(s1) < len(s2):
            s1, s2 = s2, s1
        previous = list(range(len(s2) + 1))
        for i, a in enumerate(s1, 1):
            current = [i] + [0] * len(s2)
            for j, b in enumerate(s2, 1):
                current[j] = min(previous[j] + 1, current[j - 1] + 1,
                                 previous[j - 1] + (a != b))
            previous = current
        return previous[-1]
