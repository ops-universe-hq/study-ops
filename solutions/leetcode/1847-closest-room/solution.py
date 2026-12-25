class Solution:
    def closestRoom(self, rooms, queries):
        from sortedcontainers import SortedList
        rooms.sort(key=lambda a:a[1])
        s = SortedList()
        ans = [-1]*len(queries)
        for i in sorted(range(len(queries)),key=lambda i:-queries[i][1]):
            x,size = queries[i]
            while rooms and rooms[-1][1]>=size:
                s.add(rooms.pop()[0])
            if s:
                j = s.bisect_left(x)
                opts = s[max(0,j-1):j+1]
                ans[i] = min(opts,key=lambda v:(abs(v-x),v))
        return ans
