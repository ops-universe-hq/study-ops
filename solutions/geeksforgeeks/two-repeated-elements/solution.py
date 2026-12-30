class Solution:
    def twoRepeated(self, arr):
        seen = set()
        out = []
        for x in arr:
            if x in seen:
                out.append(x)
            seen.add(x)
        return out
