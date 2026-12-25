class Solution:
    def largestComponentSize(self, nums: List[int]) -> int:
        parent={x:x for x in nums};size={x:1 for x in nums}
        def find(x):
            if parent[x]!=x:parent[x]=find(parent[x])
            return parent[x]
        def union(a,b):
            a,b=find(a),find(b)
            if a!=b:parent[b]=a;size[a]+=size[b]
        owner={}
        for num in nums:
            x=num;p=2
            while p*p<=x:
                if x%p==0:
                    if p in owner:union(num,owner[p])
                    else:owner[p]=num
                    while x%p==0:x//=p
                p+=1
            if x>1:
                if x in owner:union(num,owner[x])
                else:owner[x]=num
        return max(size[find(x)] for x in nums)
