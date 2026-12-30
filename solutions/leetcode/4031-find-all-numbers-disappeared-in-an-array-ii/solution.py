class Solution:
    def findDisappearedNumbers(self, nums, lower, upper):
        result = []
        for x in sorted(set(nums)):
            if x < lower:
                continue
            if x > upper:
                break
            if x > lower:
                result.append([lower,x-1])
            lower = x+1
        if lower <= upper:
            result.append([lower,upper])
        return result
