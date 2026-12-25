class Solution:
    def scheduleCourse(self, courses):
        from heapq import heappush, heappop
        heap = []
        total = 0
        for duration,end in sorted(courses,key=lambda p:p[1]):
            total += duration
            heappush(heap,-duration)
            if total > end:
                total += heappop(heap)
        return len(heap)
