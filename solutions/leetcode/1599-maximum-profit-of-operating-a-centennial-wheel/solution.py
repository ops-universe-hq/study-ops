class Solution:
    def minOperationsMaxProfit(self,customers,boardingCost,runningCost):
        i=waiting=profit=best=0
        ans=-1
        while i<len(customers) or waiting:
            if i<len(customers): waiting+=customers[i]
            i+=1
            count=min(waiting,4)
            waiting-=count
            profit+=count*boardingCost-runningCost
            if profit>best: best,ans=profit,i
        return ans
