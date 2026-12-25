class Solution:
    def oddEvenJumps(self, arr):
        n = len(arr)
        def jumps(order):
            nxt = [-1]*n
            stack = []
            for i in order:
                while stack and stack[-1]<i:
                    nxt[stack.pop()] = i
                stack.append(i)
            return nxt
        up = jumps(sorted(range(n),key=lambda i:arr[i]))
        down = jumps(sorted(range(n),key=lambda i:-arr[i]))
        a,b = [False]*(n+1),[False]*(n+1)
        a[n-1] = b[n-1] = True
        for i in range(n-2,-1,-1):
            a[i],b[i] = b[up[i]],a[down[i]]
        return sum(a)
