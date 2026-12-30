class Solution:
    def ternarySearch(self, arr, x):
        l,r = 0,len(arr)-1
        while l <= r:
            d = (r-l)//3
            a,b = l+d,r-d
            if x == arr[a] or x == arr[b]:
                return True
            if x < arr[a]:
                r = a-1
            elif x > arr[b]:
                l = b+1
            else:
                l,r = a+1,b-1
        return False
