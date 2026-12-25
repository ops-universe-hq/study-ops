class Solution:
    def findMinMoves(self, machines: list[int]) -> int:
        total=sum(machines);n=len(machines)
        if total%n:return -1
        avg=total//n;flow=ans=0
        for x in machines:
            diff=x-avg;flow+=diff;ans=max(ans,abs(flow),diff)
        return ans
