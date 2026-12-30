class Solution:
    def countMagicalPairs(self,s):
        n=len(s)
        right=defaultdict(deque)
        for i,x in enumerate(s): right[x].append(i)
        left={}
        ans=0
        for i,x in enumerate(s):
            left[x]=i
            right[x].popleft()
            if not right[x]: del right[x]
            a=sorted(left.values(),reverse=True)+[-1]
            b=sorted(q[0] for q in right.values())+[n]
            for j in range(min(len(a),len(b))-1):
                ans+=(a[j]-a[j+1])*(b[j+1]-b[j])
        return ans
