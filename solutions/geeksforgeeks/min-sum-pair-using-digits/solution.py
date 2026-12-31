class Solution:
    def minSum(self, arr):
        arr.sort()
        out = []
        carry = 0
        for i in range(len(arr)-1,-1,-2):
            carry,d = divmod(arr[i]+(arr[i-1] if i else 0)+carry,10)
            out.append(str(d))
        if carry:
            out.append(str(carry))
        return ''.join(reversed(out)).lstrip('0') or '0'
