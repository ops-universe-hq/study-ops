class Solution:
    def minJumps(self, nums):
        from collections import defaultdict,deque
        n = len(nums)
        limit = max(nums)
        prime = bytearray([1])*(limit+1)
        prime[0] = prime[1] = 0
        for i in range(2,int(limit**0.5)+1):
            if prime[i]:
                prime[i*i::i] = bytes((limit-i*i)//i+1)
        pos = defaultdict(list)
        for i,x in enumerate(nums):
            pos[x].append(i)
        queue = deque([0])
        dist = [-1]*n
        dist[0] = 0
        while queue:
            i = queue.popleft()
            if i==n-1:
                return dist[i]
            neighbors = [i-1,i+1]
            x = nums[i]
            if prime[x]:
                prime[x] = 0
                for v in range(x,limit+1,x):
                    neighbors.extend(pos.pop(v,()))
            for j in neighbors:
                if 0<=j<n and dist[j]<0:
                    dist[j] = dist[i]+1
                    queue.append(j)
