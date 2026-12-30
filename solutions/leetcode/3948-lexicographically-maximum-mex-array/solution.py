class Solution:
    def maximumMEX(self,nums):
        cnt=Counter(nums)
        ans=[]
        seen=set()
        m=0
        for x in nums:
            cnt[x]-=1
            seen.add(x)
            while m in seen: m+=1
            if not cnt[m]:
                ans.append(m)
                seen.clear()
                m=0
        return ans
