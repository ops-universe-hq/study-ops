class Solution:
    def sort012(self, arr):
        l = i = 0
        r = len(arr)-1
        while i<=r:
            if arr[i]==2:
                arr[i],arr[r] = arr[r],arr[i]
                r -= 1
            else:
                if arr[i]==0:
                    arr[l],arr[i] = arr[i],arr[l]
                    l += 1
                i += 1
