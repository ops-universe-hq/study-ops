class Solution:
    def minSwaps(self,nums,forbidden):
        if max(Counter(nums+forbidden).values())>len(nums): return -1
        bad=Counter(x for x,y in zip(nums,forbidden) if x==y)
        return max(max(bad.values(),default=0),(sum(bad.values())+1)//2)
