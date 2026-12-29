class Solution:
    def avoidFlood(self,rains):
        from heapq import heappop,heappush
        nextday={}
        deadline={}
        for i in reversed(range(len(rains))):
            x=rains[i]
            if x:
                if x in nextday: deadline[i]=nextday[x]
                nextday[x]=i
        full=set()
        heap=[]
        ans=[]
        for i,x in enumerate(rains):
            if x:
                if x in full: return []
                full.add(x)
                if i in deadline: heappush(heap,(deadline[i],x))
                ans.append(-1)
            else:
                lake=heappop(heap)[1] if heap else 1
                full.discard(lake)
                ans.append(lake)
        return ans
