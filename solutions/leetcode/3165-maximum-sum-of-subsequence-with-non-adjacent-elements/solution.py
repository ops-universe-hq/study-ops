class Solution:
    def maximumSumSubsequence(self, nums, queries):
        n = 1<<((len(nums)-1).bit_length())
        tree = [(0,0,0,0)]*(2*n)
        def pull(i):
            a,b,c,d = tree[2*i]
            e,f,g,h = tree[2*i+1]
            tree[i] = (max(a+g,b+e),max(a+h,b+f),max(c+g,d+e),max(c+h,d+f))
        for i,x in enumerate(nums):
            tree[n+i] = (0,0,0,max(0,x))
        for i in range(n-1,0,-1):
            pull(i)
        ans = 0
        for i,x in queries:
            i += n
            tree[i] = (0,0,0,max(0,x))
            i //= 2
            while i:
                pull(i)
                i //= 2
            ans += tree[1][3]
        return ans%1000000007
