class Solution:
    def getSum(self,nums):
        a=[0]
        for x in nums: a.extend((x,0))
        pref=list(accumulate(a,initial=0))
        p=[0]*len(a)
        c=r=ans=0
        for i in range(len(a)):
            d=min(p[2*c-i],r-i) if i<r else 0
            while i>d and i+d+1<len(a) and a[i-d-1]==a[i+d+1]: d+=1
            p[i]=d
            if i+d>r: c,r=i,i+d
            ans=max(ans,pref[i+d+1]-pref[i-d])
        return ans
