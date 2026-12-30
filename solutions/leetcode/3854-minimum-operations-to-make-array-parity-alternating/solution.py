class Solution:
    def makeParityAlternating(self, nums):
        base = min(nums)
        best = [len(nums)+1,0]
        for parity in (0,1):
            changes = [(x-i-parity)%2 for i,x in enumerate(nums)]
            steps = sum(changes)
            for lo in range(base-1,base+2):
                hi = lo
                for x,d in zip(nums,changes):
                    y = x-d if x-d>=lo else x+d
                    if y<lo:
                        break
                    hi = max(hi,y)
                else:
                    best = min(best,[steps,hi-lo])
        return best
