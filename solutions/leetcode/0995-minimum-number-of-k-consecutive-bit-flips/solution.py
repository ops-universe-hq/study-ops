class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        active=0;starts=[0]*len(nums);ans=0
        for i,x in enumerate(nums):
            active^=starts[i]
            if x==active:
                if i+k>len(nums):return -1
                ans+=1;active^=1
                if i+k<len(nums):starts[i+k]=1
        return ans
