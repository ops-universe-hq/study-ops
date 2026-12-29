class Solution:
    def divisibleByK(self, arr, k):
        if len(arr)>=k:
            return True
        mask = (1<<k)-1
        bits = 0
        for x in arr:
            r = x%k
            bits |= ((bits<<r)&mask) | (bits>>(k-r)) | (1<<r)
            if bits&1:
                return True
        return False
