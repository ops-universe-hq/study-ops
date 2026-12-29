class Solution:
    def unmarkedSumArray(self, nums, queries):
        order = sorted(range(len(nums)),key=nums.__getitem__)
        total = sum(nums)
        marked = set()
        p = 0
        ans = []
        for i,k in queries:
            if i not in marked:
                marked.add(i)
                total -= nums[i]
            while k and p<len(order):
                j = order[p]
                p += 1
                if j not in marked:
                    marked.add(j)
                    total -= nums[j]
                    k -= 1
            ans.append(total)
        return ans
