class FenwickTree:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (size + 1)

    def add(self, i, delta):
        i += 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)

    def query(self, i):
        i += 1
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & (-i)
        return s

    def query_range(self, l, r):
        if l > r:
            return 0
        return self.query(r) - self.query(l - 1)


class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        bit_sum = FenwickTree(n)
        bit_idx_sum = FenwickTree(n)

        for i, val in enumerate(nums):
            bit_sum.add(i, val)
            bit_idx_sum.add(i, i * val)

        ans = []
        for q in queries:
            if q[0] == 1:
                idx, val = q[1], q[2]
                old_val = nums[idx]
                if old_val != val:
                    nums[idx] = val
                    diff = val - old_val
                    bit_sum.add(idx, diff)
                    bit_idx_sum.add(idx, idx * diff)
            else:
                l, r = q[1], q[2]
                # Weighted sum: sum_{k=l}^{r} (k - l + 1) * nums[k]
                # = (1 - l) * sum_{k=l}^{r} nums[k] + sum_{k=l}^{r} k * nums[k]
                sum_val = bit_sum.query_range(l, r)
                idx_sum_val = bit_idx_sum.query_range(l, r)

                weighted_sum = (1 - l) * sum_val + idx_sum_val
                ans.append(weighted_sum)

        return ans
