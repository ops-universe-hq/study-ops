class Solution:
    def maximumStrongPairXor(self, nums):
        nums.sort()
        best = 0
        for b in range(nums[-1].bit_length()-1,-1,-1):
            goal = (best>>b)|1
            seen = {}
            for x in nums:
                p = x>>b
                if seen.get(p^goal,0)*2>=x:
                    best = goal<<b
                    break
                seen[p] = x
        return best
