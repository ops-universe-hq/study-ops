class Solution:
    def fullBloomFlowers(self, flowers: list[list[int]], people: list[int]) -> list[int]:
        import bisect
        starts=sorted(a for a,b in flowers);ends=sorted(b for a,b in flowers)
        return [bisect.bisect_right(starts,t)-bisect.bisect_left(ends,t) for t in people]
