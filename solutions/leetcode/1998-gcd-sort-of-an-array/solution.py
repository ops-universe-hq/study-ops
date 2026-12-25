class Solution:
    def gcdSort(self, nums):
        m = max(nums)
        parent = list(range(m+1))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        present = set(nums)
        prime = bytearray([1])*(m+1)
        for p in range(2,m+1):
            if prime[p]:
                for v in range(p,m+1,p):
                    prime[v] = 0
                    if v in present:
                        parent[find(v)] = find(p)
        return all(find(x)==find(y) for x,y in zip(nums,sorted(nums)))
