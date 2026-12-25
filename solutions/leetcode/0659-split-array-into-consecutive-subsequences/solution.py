class Solution:
    def isPossible(self,nums):
        from collections import Counter
        left=Counter(nums)
        need=Counter()
        for x in nums:
            if not left[x]: continue
            left[x]-=1
            if need[x]:
                need[x]-=1
                need[x+1]+=1
            elif left[x+1] and left[x+2]:
                left[x+1]-=1
                left[x+2]-=1
                need[x+3]+=1
            else: return False
        return True
