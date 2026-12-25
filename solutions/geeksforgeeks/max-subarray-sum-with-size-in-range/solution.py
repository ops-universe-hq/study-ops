from collections import deque

class Solution:
    def maxSubarrSum(self, arr, a, b):
        n = len(arr)
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i+1] = pref[i] + arr[i]

        ans = -float('inf')
        dq = deque()

        for i in range(1, n + 1):
            if i - a >= 0:
                while dq and dq[-1][1] >= pref[i - a]:
                    dq.pop()
                dq.append((i - a, pref[i - a]))

            while dq and dq[0][0] < i - b:
                dq.popleft()

            if dq:
                ans = max(ans, pref[i] - dq[0][1])

        return ans
