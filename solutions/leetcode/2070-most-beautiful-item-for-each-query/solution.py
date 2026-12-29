class Solution:
    def maximumBeauty(self, items, queries):
        items.sort()
        ans = [0]*len(queries)
        best = j = 0
        for i in sorted(range(len(queries)),key=queries.__getitem__):
            while j<len(items) and items[j][0]<=queries[i]:
                best = max(best,items[j][1])
                j += 1
            ans[i] = best
        return ans
