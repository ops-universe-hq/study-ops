class Solution:
    def sortJumbled(self, mapping, nums):
        def key(x):
            return int(''.join(str(mapping[int(d)]) for d in str(x)))
        return sorted(nums,key=key)
