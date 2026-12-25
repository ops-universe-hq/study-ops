class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        vals = sorted(set(nums))
        rank = {v:i+1 for i,v in enumerate(vals)}
        bit = [0] * (len(vals)+1)
        def query(i):
            total = 0
            while i: total += bit[i]; i -= i & -i
            return total
        def add(i):
            while i < len(bit): bit[i] += 1; i += i & -i
        ans = []
        for x in reversed(nums):
            r = rank[x]
            ans.append(query(r-1))
            add(r)
        return ans[::-1]
