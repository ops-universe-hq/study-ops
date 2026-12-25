class Solution:
    def maximizeXor(self, nums, queries):
        nums.sort()
        tree = {}
        ans = [-1]*len(queries)
        i = 0
        for j in sorted(range(len(queries)),key=lambda j:queries[j][1]):
            x,m = queries[j]
            while i<len(nums) and nums[i]<=m:
                node = tree
                for b in reversed(range(30)):
                    node = node.setdefault(nums[i]>>b&1,{})
                i += 1
            if i:
                node = tree
                v = 0
                for b in reversed(range(30)):
                    bit = (x>>b&1)^1
                    if bit in node:
                        v |= 1<<b
                    else:
                        bit ^= 1
                    node = node[bit]
                ans[j] = v
        return ans
