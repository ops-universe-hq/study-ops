class Solution:
    def countOfPeaks(self,nums,queries):
        from sortedcontainers import SortedList
        n=len(nums)
        peaks=SortedList([0,n-1])
        bit=[0]*(n+1)
        def choose(x): return x*(x-1)//2
        def add(i,x):
            while i<=n:
                bit[i]+=x
                i+=i&-i
        def pref(i):
            s=0
            while i:
                s+=bit[i]
                i&=i-1
            return s
        def update(i):
            if not 0<i<n-1: return
            j=peaks.bisect_left(i)
            old=peaks[j]==i
            if old==(nums[i-1]<nums[i]>nums[i+1]): return
            a,b=peaks[j-1],peaks[j+old]
            delta=-1 if old else 1
            add(i,delta*choose(i-a))
            add(b,delta*(choose(b-i)-choose(b-a)))
            if old: peaks.pop(j)
            else: peaks.add(i)
        for i in range(1,n-1): update(i)
        ans=[]
        for t,l,r in queries:
            if t==2:
                nums[l]=r
                for i in (l-1,l,l+1): update(i)
            else:
                a=peaks[peaks.bisect_right(l)]
                b=peaks[peaks.bisect_left(r)-1]
                if a>b: ans.append(0)
                else:
                    gaps=pref(b)-pref(a)+choose(a-l)+choose(r-b)
                    ans.append(choose(r-l)-gaps)
        return ans
