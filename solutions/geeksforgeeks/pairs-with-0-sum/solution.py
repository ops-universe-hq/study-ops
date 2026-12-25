class Solution:
    def getPairs(self, arr):
        arr.sort()
        seen = set()
        pairs = set()

        for num in arr:
            target = -num
            if target in seen:
                pairs.add((min(num, target), max(num, target)))
            seen.add(num)

        result = sorted(list(pairs))
        return [list(p) for p in result]
