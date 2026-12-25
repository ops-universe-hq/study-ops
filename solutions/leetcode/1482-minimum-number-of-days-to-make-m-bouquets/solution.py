class Solution:
    def minDays(self, bloomDay, m, k):
        if m*k>len(bloomDay): return -1
        lo,hi=min(bloomDay),max(bloomDay)
        while lo<hi:
            mid=(lo+hi)//2
            run=made=0
            for x in bloomDay:
                run=run+1 if x<=mid else 0
                if run==k:
                    made+=1
                    run=0
            if made>=m: hi=mid
            else: lo=mid+1
        return lo
