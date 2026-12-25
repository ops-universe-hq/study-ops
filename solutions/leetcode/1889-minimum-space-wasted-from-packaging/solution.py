class Solution:
    def minWastedSpace(self, packages, boxes):
        from bisect import bisect_right
        packages.sort()
        best = float('inf')
        for sizes in boxes:
            if max(sizes)<packages[-1]:
                continue
            i = total = 0
            for x in sorted(sizes):
                j = bisect_right(packages,x)
                total += (j-i)*x
                i = j
            best = min(best,total)
        if best==float('inf'):
            return -1
        return (best-sum(packages))%1000000007
