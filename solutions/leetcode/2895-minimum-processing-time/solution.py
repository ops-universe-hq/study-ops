from typing import List

class Solution:
    def minProcessingTime(self, processorTime: List[int], tasks: List[int]) -> int:
        processorTime.sort()
        tasks.sort(reverse=True)

        max_time = 0
        for i, p_time in enumerate(processorTime):
            # Each processor takes 4 tasks. The tasks are sorted descending,
            # so the largest remaining tasks are at indices i * 4 to i * 4 + 3.
            # To minimize the maximum completion time, we pair the largest tasks
            # with the earliest available processors. Wait, to minimize the max time,
            # the processor that becomes available *earliest* should take the *largest* tasks!
            # Let's re-verify:
            # processorTime is sorted ascending (earliest first).
            # tasks is sorted descending (largest first).
            # So processorTime[0] (earliest) takes tasks[0:4] (largest 4 tasks).
            # This is the greedy approach.
            current_max = p_time + max(tasks[i * 4], tasks[i * 4 + 1], tasks[i * 4 + 2], tasks[i * 4 + 3])
            if current_max > max_time:
                max_time = current_max

        return max_time
