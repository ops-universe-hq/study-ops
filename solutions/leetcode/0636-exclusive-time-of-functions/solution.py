class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        ans = [0] * n
        stack = []
        prev = 0
        for log in logs:
            fid, event, time = log.split(":")
            fid, time = int(fid), int(time)
            if event == "start":
                if stack: ans[stack[-1]] += time - prev
                stack.append(fid)
                prev = time
            else:
                ans[stack.pop()] += time - prev + 1
                prev = time + 1
        return ans
