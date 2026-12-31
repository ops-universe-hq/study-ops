class Solution:
    def closest3Sum(self,arr,target):
        arr.sort()
        ans=sum(arr[:3])
        for i,x in enumerate(arr):
            l,r=i+1,len(arr)-1
            while l<r:
                v=x+arr[l]+arr[r]
                if (abs(v-target),-v)<(abs(ans-target),-ans): ans=v
                if v==target: return v
                if v<target: l+=1
                else: r-=1
        return ans
