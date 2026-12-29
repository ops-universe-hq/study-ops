class Solution:
    def relocateMarbles(self, nums, moveFrom, moveTo):
        pos = set(nums)
        for a,b in zip(moveFrom,moveTo):
            pos.remove(a)
            pos.add(b)
        return sorted(pos)
