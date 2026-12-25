class Solution:
    def maxSatisfied(self, customers, grumpy, minutes):
        base=extra=best=0
        for i,x in enumerate(customers):
            if grumpy[i]: extra+=x
            else: base+=x
            j=i-minutes
            if j>=0 and grumpy[j]: extra-=customers[j]
            best=max(best,extra)
        return base+best
