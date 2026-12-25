class Solution:
    def circularArrayLoop(self,nums):
        n=len(nums)
        done=set()
        for i,v in enumerate(nums):
            seen=set()
            j=i
            while j not in done and nums[j]*v>0:
                if j in seen: return True
                seen.add(j)
                k=(j+nums[j])%n
                if k==j: break
                j=k
            done.update(seen)
        return False
