class Solution:
    def resultArray(self, nums, k, queries):
        size = 1 << (len(nums)-1).bit_length()
        empty = (1%k,[0]*k)
        tree = [empty]*(2*size)
        def leaf(x):
            x %= k
            a = [0]*k
            a[x] = 1
            return x,a
        def join(left,right):
            x,a = left
            y,b = right
            z = a.copy()
            for i,v in enumerate(b):
                z[x*i%k] += v
            return x*y%k,z
        for i,x in enumerate(nums):
            tree[size+i] = leaf(x)
        for i in range(size-1,0,-1):
            tree[i] = join(tree[2*i],tree[2*i+1])
        ans = []
        for i,v,start,x in queries:
            i += size
            tree[i] = leaf(v)
            while i>1:
                i >>= 1
                tree[i] = join(tree[2*i],tree[2*i+1])
            j = size+start
            cur = tree[j]
            while j>1:
                if j%2==0:
                    cur = join(cur,tree[j+1])
                j >>= 1
            ans.append(cur[1][x])
        return ans
