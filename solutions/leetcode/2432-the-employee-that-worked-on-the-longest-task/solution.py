class Solution:
    def hardestWorker(self, n: int, logs: list[list[int]]) -> int:
        max_time = 0
        ans_id = n
        prev_time = 0

        for emp_id, leave_time in logs:
            duration = leave_time - prev_time
            if duration > max_time:
                max_time = duration
                ans_id = emp_id
            elif duration == max_time:
                if emp_id < ans_id:
                    ans_id = emp_id
            prev_time = leave_time

        return ans_id
