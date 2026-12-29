class Solution:
    def numFriendRequests(self,ages):
        from collections import Counter
        c=Counter(ages)
        total=0
        for a,n in c.items():
            for b,m in c.items():
                if a/2+7<b<=a:
                    total+=n*(m-(a==b))
        return total
