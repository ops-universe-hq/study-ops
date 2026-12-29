class Solution:
    def shipWithinDays(self,weights,days):
        lo,hi=max(weights),sum(weights)
        while lo<hi:
            cap=(lo+hi)//2
            d=1
            load=0
            for w in weights:
                if load+w>cap:
                    d+=1
                    load=0
                load+=w
            if d>days: lo=cap+1
            else: hi=cap
        return lo
