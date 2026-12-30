class Solution:
    def countSubarrays(self,nums,k,m):
        a,b=Counter(),Counter()
        l=r=good=ans=0
        for v in nums:
            a[v]+=1
            b[v]+=1
            if b[v]==m: good+=1
            while len(a)>k:
                x=nums[l]
                l+=1
                a[x]-=1
                if a[x]==0: del a[x]
            while good>=k:
                y=nums[r]
                r+=1
                if b[y]==m: good-=1
                b[y]-=1
            ans+=max(0,r-l)
        return ans
