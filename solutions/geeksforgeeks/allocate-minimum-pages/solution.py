class Solution:
    def findPages(self, arr, k):
        if len(arr)<k:
            return -1
        l,r = max(arr),sum(arr)
        while l < r:
            m = (l+r)//2
            students,pages = 1,0
            for x in arr:
                if pages+x > m:
                    students += 1
                    pages = 0
                pages += x
            if students <= k:
                r = m
            else:
                l = m+1
        return l
