class Solution:
    def getDistances(self, arr):
        ans = [0]*len(arr)
        for order in (range(len(arr)),reversed(range(len(arr)))):
            stats = {}
            for i in order:
                count,total = stats.get(arr[i],(0,0))
                ans[i] += abs(i*count-total)
                stats[arr[i]] = count+1,total+i
        return ans
