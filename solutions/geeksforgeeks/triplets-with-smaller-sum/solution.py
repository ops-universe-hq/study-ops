class Solution:
    def countTriplets(self,sum,arr):
        arr.sort()
        ans=0
        for i,x in enumerate(arr):
            l,r=i+1,len(arr)-1
            while l<r:
                if arr[l]+arr[r]+x<sum:
                    ans+=r-l
                    l+=1
                else: r-=1
        return ans
