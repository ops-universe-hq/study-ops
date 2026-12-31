class Solution:
    def countTriplets(self, arr, l, r):
        arr.sort()
        def count(t):
            ans = 0
            for i,x in enumerate(arr):
                a,b = i+1,len(arr)-1
                while a<b:
                    if x+arr[a]+arr[b]<=t:
                        ans += b-a
                        a += 1
                    else:
                        b -= 1
            return ans
        return count(r)-count(l-1)
