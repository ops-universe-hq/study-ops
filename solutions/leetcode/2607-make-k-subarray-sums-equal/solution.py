class Solution:
    def makeSubKSumEqual(self, arr, k):
        from math import gcd
        step = gcd(k,len(arr))
        total = 0
        for i in range(step):
            group = sorted(arr[i::step])
            median = group[len(group)//2]
            total += sum(abs(x-median) for x in group)
        return total
