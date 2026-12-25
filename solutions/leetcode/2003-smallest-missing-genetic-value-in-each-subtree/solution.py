class Solution:
    def smallestMissingValueSubtree(self, parents, nums):
        ans = [1]*len(nums)
        if 1 not in nums:
            return ans
        children = [[] for _ in nums]
        for i,p in enumerate(parents):
            if p>=0:
                children[p].append(i)
        seen = set()
        i = nums.index(1)
        missing = 1
        while i>=0:
            stack = [i]
            while stack:
                x = stack.pop()
                if nums[x] not in seen:
                    seen.add(nums[x])
                    stack.extend(children[x])
            while missing in seen:
                missing += 1
            ans[i] = missing
            i = parents[i]
        return ans
