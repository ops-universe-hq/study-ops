class Solution:
    def fourSum(self, arr, x):
        seen = set()
        for j,v in enumerate(arr):
            for k in range(j+1,len(arr)):
                if x-v-arr[k] in seen:
                    return True
            seen.update(v+arr[i] for i in range(j))
        return False
